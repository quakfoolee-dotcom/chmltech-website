"""Peak shaving at a small plant: load forecasts, battery dispatch and demand charges
(Chmltech Online Journal, Vol. 106, Issue 47; paper A7 of the series "AI for smart manufacturing"). V2, Dec 22 2026.

Question: a plant pays a monthly demand charge on its highest 15-minute demand. How much of that charge can a battery
remove, how good does the load forecast that steers the battery need to be, and does it pay, compared with fixing the
power factor?

Data: one year (2018) of 15-minute electricity use of a small steel plant (DAEWOO Steel Co., Gwangyang, Korea), UCI Machine
Learning Repository dataset 851 "Steel Industry Energy Consumption" (CC BY 4.0), file Steel_industry_data.csv. Demand
in kW = kWh per 15 min x 4. The plant is priced as if it were on BC Hydro's Large General Service rate (see TARIFF),
with the power factor computed as the tariff defines it, from the month's total kWh and lagging kVArh.

Forecasts (made at midnight for the next 96 intervals, from data up to midnight only)
  NAIVE     the same day last week
  PROFILE   mean of the same weekday over the last four weeks (holidays treated as Sundays)
  MAX4      the highest load in each interval over the same weekday of the last four weeks
  GBM       gradient-boosted trees (scikit-learn HistGradientBoosting) on calendar, holiday and lagged-load features,
            retrained every Monday on all earlier days
  GBM-Q90   the same, trained for the 90th percentile of the load (quantile loss)
  PERFECT   the actual load (an upper bound)

Battery dispatch (greedy, 15-minute steps): discharge when load exceeds the day's threshold, recharge below it without
raising the grid demand above it. The day's threshold is the lowest the battery could hold on the forecast day from its
state of charge at midnight, plus a margin, and never below the month's peak so far (once a peak is set, holding the
demand below it saves nothing).
  NONE          no battery
  RATCHET       no forecast: each month starts at half of last month's peak and the threshold then rises with the month's
                running peak
  FIXED         no forecast: threshold = last month's peak minus 75% of the battery's power (V1's baseline)
  MPC-<forecast> the forecast-based threshold re-planned every hour for the rest of the day, with the forecast shifted by
                the latest forecast error (fading by 20% per interval)
  FC-<forecast> forecast-based threshold as above (NAIVE, PROFILE, GBM with margins, GBM-Q90)
  OPTIMAL       perfect knowledge of the whole month: the lowest monthly peak the battery could hold (binary search)

Economics: demand and energy charges, battery losses, battery capital cost annualised, and a power-factor check.
Usage: python3 peakshave_V2.py          writes results_V2.json (a few minutes on two cores)
Changelog
  V1 (Dec 21 2026): first issue.
  V2 (Dec 22 2026): after the red team and the reference check. BC Hydro LGS rates in force from 1 Apr 2026; power factor
      from monthly totals of kWh and lagging kVArh (tariff definition), with per-interval and net-reactive conventions as
      sensitivities; safety margin added before the running-peak floor (V1 bug); RATCHET no-forecast rule and MAX4 forecast
      added; bills and power factor over all 12 months; month-level bootstrap intervals for each rule's share of the
      perfect-foresight saving; break-even demand charge and installed cost.
"""
import json, os, sys, time
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
try:
    from numba import njit
except ImportError:                                    # runs without numba, about 50 times slower
    def njit(*a, **k):
        return (lambda f: f) if not (a and callable(a[0])) else a[0]

HERE = os.path.dirname(os.path.abspath(__file__))
DT = 0.25                                              # h per interval
NI = 96                                                # intervals per day
# BC Hydro Large General Service (rate schedules 1600/1601/1610/1611), Electric Tariff
TARIFF = dict(demand=13.83, energy=0.0679, basic_per_day=0.2999)   # in force from 1 Apr 2026 (BCUC Order G-76-25)
# BC Hydro power factor surcharge: % of all other charges, by billing-period average power factor
PF_BANDS = [(90, 0), (88, 2), (85, 4), (80, 9), (75, 16), (70, 24), (65, 34), (60, 44), (55, 57), (50, 72), (0, 80)]
# battery: usable energy E (kWh), power P = C_RATE x E, round-trip efficiency
C_RATE = 1.0
RTE = 0.90
SIZES = [25, 50, 75, 100, 150, 200, 300, 400]
# illustrative installed cost of a small behind-the-meter lithium-ion system (CAD): energy + power + fixed
COST_E, COST_P, COST_FIX = 450.0, 550.0, 40000.0
LIFE, RATE, OM = 10, 0.07, 0.02                        # years, discount rate, O&M share of capital per year
CRF = RATE * (1 + RATE) ** LIFE / ((1 + RATE) ** LIFE - 1)
# Korean public holidays 2018 (plant ran light load on most of them)
HOLIDAYS = ["2018-01-01", "2018-02-15", "2018-02-16", "2018-02-17", "2018-03-01", "2018-05-05", "2018-05-07", "2018-05-22",
            "2018-06-06", "2018-06-13", "2018-08-15", "2018-09-23", "2018-09-24", "2018-09-25", "2018-09-26", "2018-10-03",
            "2018-10-09", "2018-12-25"]
TEST_FROM = "2018-03-01"                               # Jan-Feb: warm-up for the forecasts and the FIXED rule


def load_data():
    d = pd.read_csv(os.path.join(HERE, "Steel_industry_data.csv"))
    d.columns = [c.strip("\ufeff") for c in d.columns]
    # rows are in time order, each labelled with the END of its interval; the file labels each day's closing midnight with
    # that same day's date (e.g. the row after 01/01/2018 23:45 reads 01/01/2018 00:00), so index by position instead
    d.index = pd.Timestamp("2018-01-01") + pd.to_timedelta(np.arange(len(d)) * 15, unit="min")      # interval start
    kw = d["Usage_kWh"].values * 4.0
    kvarh = d["Lagging_Current_Reactive.Power_kVarh"].values
    global LEAD
    LEAD = d["Leading_Current_Reactive_Power_kVarh"].values.reshape(-1, NI)
    days = pd.DatetimeIndex(sorted(set(d.index.normalize())))
    assert len(kw) == len(days) * NI
    return d.index, kw.reshape(len(days), NI), d["Usage_kWh"].values.reshape(len(days), NI), kvarh.reshape(len(days), NI), days


# ---------------- forecasts ----------------
def calendar(days):
    hol = days.strftime("%Y-%m-%d").isin(HOLIDAYS)
    dow = np.where(hol, 6, days.dayofweek)            # holidays behave like Sundays
    return dow, hol


def fc_naive(L, days):
    F = np.full_like(L, np.nan); F[7:] = L[:-7]; return F


def fc_profile(L, days):
    dow, _ = calendar(days); F = np.full_like(L, np.nan)
    for i in range(len(days)):
        same = [j for j in range(i - 1, -1, -1) if dow[j] == dow[i]][:4]
        if same: F[i] = L[same].mean(0)
    return F


def features(L, days, i):
    """Features for every interval of day i, using data up to the end of day i-1 only."""
    dow, hol = calendar(days)
    same = [j for j in range(i - 1, -1, -1) if dow[j] == dow[i]][:4]
    prof = L[same].mean(0) if same else L[i - 1]
    lag1, lag7 = L[i - 1], L[i - 7]
    k = np.arange(NI)
    return np.c_[k, np.full(NI, dow[i]), np.full(NI, hol[i]), np.full(NI, days[i].month), prof, lag1, lag7,
                 np.full(NI, L[i - 1].mean()), np.full(NI, L[i - 1].max()), np.full(NI, L[i - 7].max()),
                 np.full(NI, dow[i - 1])]


def fc_max4(L, days):
    F = np.full_like(L, np.nan)
    for i in range(28, len(days)): F[i] = L[[i - 7, i - 14, i - 21, i - 28]].max(0)
    return F


def fc_gbm(L, days, quantile=None, start=28):
    F = np.full_like(L, np.nan); model = None
    X_all = {i: features(L, days, i) for i in range(14, len(days))}
    for i in range(start, len(days)):
        if model is None or days[i].dayofweek == 0:    # retrain every Monday on all earlier days
            X = np.vstack([X_all[j] for j in range(14, i)]); y = np.concatenate([L[j] for j in range(14, i)])
            kw = dict(max_iter=300, learning_rate=0.05, max_leaf_nodes=31, min_samples_leaf=40, random_state=0)
            model = HistGradientBoostingRegressor(loss="quantile", quantile=quantile, **kw) if quantile else HistGradientBoostingRegressor(**kw)
            model.fit(X, y)
        F[i] = np.maximum(model.predict(X_all[i]), 0)
    return F


# ---------------- battery ----------------
@njit(cache=True)
def run_day(load, T, soc, E, P, eta):
    """Greedy dispatch for one day at threshold T (raised to the running peak when exceeded).
    Returns grid demand, end state of charge (kWh), max grid demand."""
    n = load.shape[0]; grid = np.empty(n); thr = T; mx = 0.0
    for k in range(n):
        L = load[k]
        if L > thr:
            d = min(P, L - thr, soc * eta / DT)        # kW delivered
            soc -= d * DT / eta; g = L - d
        else:
            c = min(P, thr - L, (E - soc) / (eta * DT))
            soc += c * DT * eta; g = L + c
        grid[k] = g
        if g > thr: thr = g                            # the month's peak is now higher: no point holding below it
        if g > mx: mx = g
    return grid, soc, mx


@njit(cache=True)
def min_threshold(load, soc, E, P, eta, floor):
    """Lowest threshold the battery could hold over `load` starting from `soc` (binary search)."""
    hi = load.max()
    if hi <= floor: return floor
    lo = max(floor, hi - P)
    _, _, m = run_day(load, lo, soc, E, P, eta)
    if m <= lo + 1e-6: return lo
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        _, _, m = run_day(load, mid, soc, E, P, eta)
        if m <= mid + 1e-6: hi = mid
        else: lo = mid
    return hi


def simulate(L, days, E, policy, F=None, margin=0.0, prev_peak=None):
    """Simulate the test period. Returns grid demand (days x 96) and monthly peaks."""
    P = C_RATE * E; eta = np.sqrt(RTE); soc = E
    G = L.copy(); months = days.to_period("M"); mpeak = {}
    test = np.where(days >= pd.Timestamp(TEST_FROM))[0]
    for i in test:
        m = months[i]; mp = mpeak.get(m, 0.0)
        if E == 0 or policy == "NONE":
            G[i] = L[i]; mpeak[m] = max(mp, L[i].max()); continue
        if policy == "OPTIMAL":
            if m not in mpeak:                          # first day of the month: plan the whole month with foresight
                idx = np.where(months == m)[0]; whole = L[idx].ravel()
                opt_T = min_threshold(whole, soc, E, P, eta, 0.0); mpeak["_T" + str(m)] = opt_T
            T = max(mp, mpeak["_T" + str(m)])
        elif policy == "FIXED":
            T = max(mp, prev_peak[m] - 0.75 * P)
        elif policy == "RATCHET":
            T = max(mp, 0.5 * prev_peak[m])
        elif policy == "MPC":                           # re-plan every hour with the forecast corrected by the latest reading
            g = np.empty(NI); thr = mp; mx = 0.0
            for h in range(24):
                a = 4 * h; rem = F[i][a:].copy()
                if h > 0:
                    err = L[i][a - 1] - F[i][a - 1]
                    rem = np.maximum(rem + err * 0.8 ** np.arange(1, len(rem) + 1), 0)
                T = max(thr, min_threshold(rem, soc, E, P, eta, 0.0) + margin)
                gh, soc, mh = run_day(L[i][a:a + 4], T, soc, E, P, eta)
                g[a:a + 4] = gh; thr = max(thr, mh); mx = max(mx, mh)
            G[i] = g; mpeak[m] = max(mp, mx); continue
        else:
            T = max(mp, min_threshold(F[i], soc, E, P, eta, 0.0) + margin)   # margin before the running-peak floor
        g, soc, mx = run_day(L[i], T, soc, E, P, eta)
        G[i] = g; mpeak[m] = max(mp, mx)
    return G, {str(k): v for k, v in mpeak.items() if not str(k).startswith("_")}


def pf_month(kwh_i, lag_i, lead_i, conv="totals"):
    """Average power factor for a month (%). totals: tariff definition, kWh / sqrt(kWh^2 + lagging kVArh^2) from monthly
    totals. interval: per-interval kVAh summed, lagging only. net: per-interval kVAh with net reactive (lagging - leading)."""
    if conv == "totals": return 100 * kwh_i.sum() / np.hypot(kwh_i.sum(), lag_i.sum())
    q = lag_i if conv == "interval" else lag_i - lead_i
    return 100 * kwh_i.sum() / np.sqrt(kwh_i ** 2 + q ** 2).sum()


def bill(G, kvarh, days, with_pf=True, all_months=False, conv="totals", lead=None):
    """Monthly bill items (test period, or all months): demand, energy, basic, PF surcharge."""
    months = days.to_period("M"); test = days >= pd.Timestamp(TEST_FROM); out = {}
    for m in sorted(set(months if all_months else months[test])):
        idx = np.where(months == m)[0]; g = G[idx]
        peak = g.max(); kwh = g.sum() * DT
        pf = pf_month(g * DT, kvarh[idx], (lead if lead is not None else LEAD)[idx], conv)
        dem = TARIFF["demand"] * peak; en = TARIFF["energy"] * kwh; bas = TARIFF["basic_per_day"] * len(idx)
        sur = next(s for lim, s in PF_BANDS if pf >= lim) if with_pf else 0
        out[str(m)] = dict(peak=float(peak), kwh=float(kwh), pf=float(pf), demand=dem, energy=en, basic=bas,
                           pf_surcharge=(dem + en + bas) * sur / 100, surcharge_pct=sur)
    return out


def battery_cost(E):
    cap = COST_E * E + COST_P * C_RATE * E + COST_FIX
    return cap, cap * (CRF + OM)


def main():
    global C_RATE
    t0 = time.time()
    idx, L, kwh, kvarh, days = load_data()
    months = days.to_period("M")
    load_peak = {m: L[months == m].max() for m in sorted(set(months))}
    prev_peak = {}
    ms = sorted(set(months))
    for a, b in zip(ms[:-1], ms[1:]): prev_peak[b] = load_peak[a]
    print("forecasting ...", flush=True)
    FC = {"NAIVE": fc_naive(L, days), "PROFILE": fc_profile(L, days), "MAX4": fc_max4(L, days), "GBM": fc_gbm(L, days), "GBM-Q90": fc_gbm(L, days, 0.9)}
    test = days >= pd.Timestamp(TEST_FROM)
    acc = {}
    for k, F in FC.items():
        e = F[test] - L[test]
        dp = F[test].max(1) - L[test].max(1)
        acc[k] = dict(mae=float(np.nanmean(np.abs(e))), rmse=float(np.sqrt(np.nanmean(e ** 2))),
                      daily_peak_mae=float(np.nanmean(np.abs(dp))), daily_peak_bias=float(np.nanmean(dp)),
                      daily_peak_under_share=float(np.nanmean(dp < -25)))
        print(k, {a: round(b, 2) for a, b in acc[k].items()}, flush=True)
    acc["mean_load"] = float(L[test].mean()); acc["mean_daily_peak"] = float(L[test].max(1).mean())
    base = bill(L, kvarh, days)
    base_tot = {k: sum(v[k] for v in base.values()) for k in ("demand", "energy", "basic", "pf_surcharge")}
    print("base bill", {k: round(v) for k, v in base_tot.items()}, flush=True)
    policies = [("RATCHET", None, 0.0), ("FIXED", None, 0.0), ("FC-NAIVE", "NAIVE", 0.0), ("FC-PROFILE", "PROFILE", 0.0),
                ("FC-MAX4", "MAX4", 0.0), ("FC-GBM", "GBM", 0.0), ("FC-GBM+25", "GBM", 25.0), ("FC-GBM+50", "GBM", 50.0),
                ("FC-GBM-Q90", "GBM-Q90", 0.0), ("MPC-GBM", "GBM", 0.0), ("MPC-GBM-Q90", "GBM-Q90", 0.0),
                ("FC-PERFECT", "PERFECT", 0.0), ("OPTIMAL", None, 0.0)]
    FC["PERFECT"] = L.copy()
    res = {}
    for E in SIZES:
        for name, fk, mg in policies:
            pol = name if name in ("FIXED", "OPTIMAL", "RATCHET") else ("MPC" if name.startswith("MPC") else "FC")
            G, mp = simulate(L, days, E, pol, FC.get(fk), mg, prev_peak)
            b = bill(G, kvarh, days, with_pf=False)
            dem = sum(v["demand"] for v in b.values()); en = sum(v["energy"] for v in b.values())
            save_dem = base_tot["demand"] - dem; extra_en = en - base_tot["energy"]
            cap, ann = battery_cost(E)
            res[f"{name}|{E}"] = dict(policy=name, E=E, P=C_RATE * E, demand=dem, demand_saving=save_dem, extra_energy=extra_en,
                                     net_saving=save_dem - extra_en, capital=cap, annual_cost=ann * len(b) / 12,
                                     peaks={m: v["peak"] for m, v in b.items()},
                                     months_worse_than_none=int(sum(b[m]["peak"] > base[m]["peak"] + 1e-6 for m in b)))
        print(f"E={E}: " + " ".join(f"{n} {res[f'{n}|{E}']['demand_saving']:.0f}" for n, _, _ in policies) + f" ({time.time()-t0:.0f} s)", flush=True)
    # sensitivity: a slower battery (power = half the energy)
    sens = {}
    C_RATE = 0.5
    for E in SIZES:
        for name, fk in (("RATCHET", None), ("FIXED", None), ("FC-GBM-Q90", "GBM-Q90"), ("OPTIMAL", None)):
            pol = name if name in ("FIXED", "OPTIMAL", "RATCHET") else "FC"
            G, _ = simulate(L, days, E, pol, FC.get(fk), 0.0, prev_peak)
            b = bill(G, kvarh, days, with_pf=False)
            sens[f"{name}|{E}"] = dict(demand_saving=base_tot["demand"] - sum(v["demand"] for v in b.values()),
                                      capital=battery_cost(E)[0])
    C_RATE = 1.0
    # power factor: the smallest fixed capacitor bank (kVAr) that brings every billing month to 90% and 95%
    pf = {m: v["pf"] for m, v in base.items()}
    pfc = {}
    for target in (90.0, 95.0):
        for qc in range(0, 1001, 5):
            ok = True
            for m in sorted(set(months)):
                ii = np.where(months == m)[0]
                kq = np.maximum(kvarh[ii] - qc * DT, 0); kp = L[ii] * DT       # the lagging register sees only lagging kVArh
                if pf_month(kp, kq, LEAD[ii], "totals") < target: ok = False; break
            if ok: pfc[str(int(target))] = qc; break
    base12 = {c: bill(L, kvarh, days, all_months=True, conv=c) for c in ("totals", "interval", "net")}
    pf_conv = {c: dict(surcharge=sum(v["pf_surcharge"] for v in b.values()), months_below=sum(v["pf"] < 90 for v in b.values()),
                       pf={m: v["pf"] for m, v in b.items()}) for c, b in base12.items()}
    b12 = base12["totals"]
    base12_tot = {k: sum(v[k] for v in b12.values()) for k in ("demand", "energy", "basic", "pf_surcharge", "kwh")}
    lead_total = float(LEAD.sum()); lag_total = float(kvarh.sum())
    # month-level bootstrap of each rule's share of the perfect-foresight saving
    brng = np.random.default_rng(3); mlist = list(base.keys()); boot = {}
    for E in SIZES:
        so = np.array([base[m]["peak"] - res[f"OPTIMAL|{E}"]["peaks"][m] for m in mlist])
        draws = brng.integers(0, len(mlist), (4000, len(mlist)))
        for name, _, _ in policies:
            sr = np.array([base[m]["peak"] - res[f"{name}|{E}"]["peaks"][m] for m in mlist])
            sh = sr[draws].sum(1) / so[draws].sum(1)
            boot[f"{name}|{E}"] = [float(np.percentile(sh, 2.5)), float(np.percentile(sh, 97.5))]
    # break-even: demand charge at which the perfect-foresight saving equals the annual cost, and installed cost
    be = {}
    for E in SIZES:
        sv = res[f"OPTIMAL|{E}"]["demand_saving"] * 12 / len(base); cap, ann = battery_cost(E)
        be[str(E)] = dict(saving_yr=sv, cost_yr=ann, demand_rate_needed=TARIFF["demand"] * ann / sv, capital_max=sv / (CRF + OM))
    out = dict(version="V2", tariff=TARIFF, pf_bands=PF_BANDS, c_rate=C_RATE, rte=RTE, sizes=SIZES,
               cost=dict(E=COST_E, P=COST_P, fixed=COST_FIX, life=LIFE, rate=RATE, om=OM, crf=CRF),
               test_from=TEST_FROM, test_months=len(base), accuracy=acc, base=base, base_total=base_tot,
               load_peak={str(k): float(v) for k, v in load_peak.items()}, monthly_pf=pf, pf_bank_kvar=pfc, results=res,
               base12=b12, base12_total=base12_tot, pf_conventions=pf_conv, lead_kvarh=lead_total, lag_kvarh=lag_total,
               bootstrap=boot, breakeven=be, year_mwh=float(L.sum() * DT / 1000), year_mean_kw=float(L.mean()),
               sensitivity_c05=sens,
               example_day=None)
    # an example: the day of the test period's highest load, GBM forecast and dispatch at 100 kWh
    i = int(np.argmax(np.where(test, L.max(1), 0)))
    G, _ = simulate(L, days, 100, "FC", FC["GBM"], 0.0, prev_peak)
    out["example_day"] = dict(date=str(days[i].date()), load=L[i].round(1).tolist(), gbm=FC["GBM"][i].round(1).tolist(),
                              q90=FC["GBM-Q90"][i].round(1).tolist(), grid_gbm100=G[i].round(1).tolist())
    # monthly daily-peak series for a figure
    out["daily_peak"] = dict(dates=[str(d.date()) for d in days[test]], load=L[test].max(1).round(1).tolist(),
                             gbm=FC["GBM"][test].max(1).round(1).tolist(), profile=FC["PROFILE"][test].max(1).round(1).tolist())
    json.dump(out, open(os.path.join(HERE, "results_V2.json"), "w"), indent=1)
    print(f"wrote results_V2.json ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
