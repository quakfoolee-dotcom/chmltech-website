"""Derived statistics for the energy-balance benchmark (Chmltech Online Journal, Vol. 106, Issue 40). V2.

Reads scores_V1.json and the answers, and
  1. recomputes precision_V1.json and stats_V1.json (the V1 files had no script; this one reproduces them exactly
     and stops with an error if it does not),
  2. writes stats_V2.json with the figures added in the V2 revision of the paper:
       - largest recalled-property error split into water/steam values, saturation temperatures and the rest
         (own data, reasoning only), and the largest error per property;
       - per-session and per-problem counts with two-sided 95% Clopper-Pearson intervals, and one-sided 95% upper
         bounds where no failure was seen;
       - the E4 converter sensitivity to the choice of heat of formation of NH3 and to the heat-capacity basis
         (CoolProp ideal-gas Cp0, the same functions as refsolve_V1.py).
Results are clustered by session and problem, so every interval here treats clustered results as independent and
is optimistic.
Usage: python derive_stats_V2.py
"""
import json, os
from scipy.stats import beta

HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(HERE, "scores_V1.json"), encoding="utf-8"))
REF = json.load(open(os.path.join(HERE, "references_V1.json"), encoding="utf-8"))
RUNS = ["haiku_r1", "haiku_r2", "sonnet_r1", "sonnet_r2", "opus_r1", "opus_r2"]
CONDS = ["given", "own", "code"]
P7 = [f"E{i}" for i in range(1, 8)]
isT = lambda k: k.startswith("T_") or k.endswith("_C")


def ans(c, r, p): return json.load(open(os.path.join(HERE, "answers", c, r, p + ".json"), encoding="utf-8"))


def cp2(k, n):
    """Two-sided 95% Clopper-Pearson interval for k events in n."""
    lo = 0.0 if k == 0 else beta.ppf(0.025, k, n - k + 1)
    hi = 1.0 if k == n else beta.ppf(0.975, k + 1, n - k)
    return [float(lo), float(hi)]


def upper1(n, k=0):
    """One-sided 95% upper bound for k events in n."""
    return float(beta.ppf(0.95, k + 1, n - k))


# 1. precision_V1.json and stats_V1.json
prec = {}
for c in CONDS:
    for r in RUNS:
        sc = S[f"{c}/{r}"]
        rel = [e for p in P7 for k, e in sc[p]["errors"].items() if e is not None and not isT(k)]
        tt = [e for p in P7 for k, e in sc[p]["errors"].items() if e is not None and isT(k)]
        pr = [e for p in P7 for k, e in (sc[p].get("property_errors") or {}).items() if e is not None and not isT(k)]
        pt = [e for p in P7 for k, e in (sc[p].get("property_errors") or {}).items() if e is not None and isT(k)]
        a4 = ans(c, r, "E4")
        prec[f"{c}/{r}"] = dict(max_rel=max(rel), max_T=max(tt), max_prop_rel=max(pr) if pr else None,
                                max_prop_T=max(pt) if pt else None, E4_T_out=a4["results"]["T_out_C"],
                                E4_dHf=a4["properties"]["dHf_NH3_kJ_per_mol"])
sm = [S[f"{c}/{r}"]["summary"] for c in CONDS for r in RUNS]
res, resn = sum(s["results"] for s in sm), sum(s["results_n"] for s in sm)
pr_, prn = sum(s["problems_all_ok"] for s in sm), sum(s["problems_n"] for s in sm)
smo = [s for s in sm if s["properties"] is not None]
pp, ppn = sum(s["properties"] for s in smo), sum(s["properties_n"] for s in smo)
stats = dict(results=[res, resn, cp2(resn - res, resn)], problems=[pr_, prn, cp2(prn - pr_, prn)],
             properties=[pp, ppn, cp2(ppn - pp, ppn)])

old_p = json.load(open(os.path.join(HERE, "precision_V1.json"), encoding="utf-8"))
old_s = json.load(open(os.path.join(HERE, "stats_V1.json"), encoding="utf-8"))
close = lambda a, b: (a is None and b is None) or (a is not None and b is not None and abs(a - b) <= 1e-12 * max(1.0, abs(b)))
for k in old_p:
    for f in old_p[k]: assert close(prec[k][f], old_p[k][f]), (k, f, prec[k][f], old_p[k][f])
for k in old_s:
    assert old_s[k][:2] == stats[k][:2] and all(close(a, b) for a, b in zip(stats[k][2], old_s[k][2])), k
print("precision_V1.json and stats_V1.json reproduced exactly")

# 2. Additional figures
WATER = {"E1": ["cp_mean_water_kJ_per_kgK"], "E2": ["h_fg_kJ_per_kg", "cp_cw_kJ_per_kgK"],
         "E3": ["h_sat_vapour_10bar_kJ_per_kg", "h_feedwater_kJ_per_kg"], "E5": ["cp_hot_mean_kJ_per_kgK", "cp_cold_mean_kJ_per_kgK"],
         "E6": ["h_f_10bar_kJ_per_kg", "h_f_2bar_kJ_per_kg", "h_fg_2bar_kJ_per_kg"], "E7": ["h_sat_vapour_5bar_kJ_per_kg", "cp_water_kJ_per_kgK"]}
per_prop = {}
for c in ("own", "code"):
    d = {}
    for r in RUNS:
        sc = S[f"{c}/{r}"]
        for p in P7:
            for k, e in sc[p]["property_errors"].items():
                if e is None: continue
                key = f"{p}.{k}"
                if key not in d or e > d[key][0]: d[key] = [e, r]
    per_prop[c] = d
own = per_prop["own"]
water_max = max(([own[f"{p}.{k}"][0], f"{p}.{k}", own[f"{p}.{k}"][1]] for p, ks in WATER.items() for k in ks), key=lambda x: x[0])
tsat_max = max(([own[k][0], k, own[k][1]] for k in own if k.split(".")[1].startswith("T_")), key=lambda x: x[0])
other = sorted(([own[k][0], k, own[k][1]] for k in own if k.split(".")[1] in ("dHf_NH3_kJ_per_mol", "cp_mean_air_kJ_per_kgK")), reverse=True)
water_cp = sorted(REF["true_properties"][p][k] for p, ks in (("E1", ["cp_mean_water_kJ_per_kgK"]), ("E2", ["cp_cw_kJ_per_kgK"]),
                  ("E5", ["cp_hot_mean_kJ_per_kgK", "cp_cold_mean_kJ_per_kgK"]), ("E7", ["cp_water_kJ_per_kgK"])) for k in ks)

sessions_ok = sum(1 for c in CONDS for r in RUNS if S[f"{c}/{r}"]["summary"]["problems_all_ok"] == 7 and S[f"{c}/{r}"]["summary"]["e8_flagged"])
fail_props = ppn - pp

# E4 sensitivity (CoolProp ideal-gas Cp0, as in refsolve_V1.py)
from CoolProp.CoolProp import PropsSI
from scipy.integrate import quad
from scipy.optimize import brentq
K = 273.15
GAS = {"H2": "Hydrogen", "N2": "Nitrogen", "NH3": "Ammonia", "Ar": "Argon", "CH4": "Methane"}
dh = lambda c, a, b: quad(lambda T: PropsSI("Cp0molar", "T", T, "P", 1e5, GAS[c]), a, b)[0]
Y = {"H2": 0.6475, "N2": 0.2158, "NH3": 0.0167, "Ar": 0.0360, "CH4": 0.0840}
n0 = {c: 1000 * y for c, y in Y.items()}; xi = 0.18 * n0["N2"]
n1 = dict(n0); n1["N2"] -= xi; n1["H2"] -= 3 * xi; n1["NH3"] += 2 * xi
Tin = 380 + K


def t_out(dhf):
    f = lambda To: sum(n1[c] * dh(c, 298.15, To) for c in n1) - sum(n0[c] * dh(c, 298.15, Tin) for c in n0) + 2 * xi * dhf * 1000
    return brentq(f, Tin, Tin + 400) - K


T0 = t_out(-45.90); To = T0 + K
PRINTED = {"H2": 29.2, "N2": 30.4, "NH3": 43.0, "Ar": 20.8, "CH4": 48.0}
mean = lambda c, a, b: dh(c, a, b) / (b - a)
bed = {c: mean(c, Tin, To) for c in GAS}
qr25 = -2 * xi * (-45.90) * 1000                                                     # kJ/h released at 25 C
dHr_in = 2 * (-45.90) * 1000 + 2 * dh("NH3", 298.15, Tin) - dh("N2", 298.15, Tin) - 3 * dh("H2", 298.15, Tin)   # kJ/kmol N2 at inlet T
via25 = lambda cp, cpo=None: 298.15 + (sum(n0[c] * cp[c] for c in n0) * (Tin - 298.15) + qr25) / sum(n1[c] * (cpo or cp)[c] for c in n1) - K
atinlet = lambda cp: Tin - xi * dHr_in / sum(n1[c] * cp[c] for c in n1) - K
DHF = {"JANAF (Chase 1998), used as reference": -45.90, "CODATA (Cox et al. 1984)": -45.94, "NBS 1982 (Wagman et al.)": -46.11,
       "ATcT v1.130 (2023)": -45.556, "ATcT v1.220": -45.554}
e4 = dict(
    true_T_out_C=T0,
    printed_cp=PRINTED,
    mean_cp_300_800K={c: mean(c, 300, 800) for c in GAS},
    mean_cp_25C_to_inlet={c: mean(c, 298.15, Tin) for c in GAS},
    mean_cp_25C_to_outlet={c: mean(c, 298.15, To) for c in GAS},
    mean_cp_over_bed={c: bed[c] for c in GAS},
    T_out_printed_cp_via_25C=via25(PRINTED),
    T_out_printed_cp_dHr_at_inlet=atinlet(PRINTED),
    T_out_bed_mean_cp_dHr_at_inlet=atinlet(bed),
    T_out_bed_mean_cp_via_25C=via25(bed),
    T_out_true_inlet_leg_printed_outlet_leg=via25({c: mean(c, 298.15, Tin) for c in GAS}, PRINTED),
    dHf_sensitivity={k: dict(dHf=v, Q_reaction_kW=-2 * xi * v * 1000 / 3600, T_out_C=t_out(v)) for k, v in DHF.items()},
)
for k in ("ATcT v1.130 (2023)", "ATcT v1.220"):
    v = e4["dHf_sensitivity"][k]
    v["reference_Q_high_by"] = 990.522 / v["Q_reaction_kW"] - 1
    v["reference_T_high_by_K"] = T0 - v["T_out_C"]
    v["haiku_minus46.11_rel_error"] = abs(-46.11 - v["dHf"]) / abs(v["dHf"])

# With code: sessions whose scripts took water from IAPWS-IF97 (iapws package) instead of CoolProp (IAPWS-95), and the
# session that integrated NIST Shomate heat capacities for the converter gases (read from scripts_agents/)
IF97_SESSIONS = ["haiku_r2", "sonnet_r1"]; SHOMATE_SESSION = "sonnet_r1"
if97_water_max = max(S[f"code/{r}"][p]["property_errors"][k] for r in IF97_SESSIONS for p, ks in WATER.items() for k in ks)
code_cross = dict(if97_sessions=IF97_SESSIONS, if97_water_property_max_rel=if97_water_max,
                  shomate_session=SHOMATE_SESSION,
                  shomate_E4_T_out_minus_ref_K=ans("code", SHOMATE_SESSION, "E4")["results"]["T_out_C"] - REF["true"]["E4"]["T_out_C"],
                  coolprop_throughout=[r for r in RUNS if r not in IF97_SESSIONS],
                  code_E4_max_abs_dev_K=max(abs(ans("code", r, "E4")["results"]["T_out_C"] - REF["true"]["E4"]["T_out_C"]) for r in RUNS))

out = dict(
    code_cross_check=code_cross,
    note="Intervals treat results as independent; they are clustered by session and problem, so the intervals are optimistic.",
    sessions_fully_right=[sessions_ok, 18, cp2(18 - sessions_ok, 18)],
    problems_fully_right=[pr_, prn, cp2(prn - pr_, prn)],
    results_one_sided_95_upper=upper1(resn, resn - res),
    properties_one_sided_95_upper=upper1(ppn, fail_props),
    properties_two_sided_95=cp2(fail_props, ppn),
    own_largest_property_error=dict(water_steam=water_max, saturation_temperature_K=tsat_max, other=other),
    largest_property_error_by_property=per_prop,
    water_cp_range=[water_cp[0], water_cp[-1], water_cp[-1] / water_cp[0] - 1],
    properties_per_session=sum(len(REF["true_properties"][p]) for p in P7),
    e4=e4,
)
json.dump(out, open(os.path.join(HERE, "stats_V2.json"), "w"), indent=1)
print("sessions fully right", out["sessions_fully_right"])
print("one-sided 95% upper: results", round(out["results_one_sided_95_upper"], 4), "properties", round(out["properties_one_sided_95_upper"], 4))
print("own largest property error: water/steam", water_max, "| T_sat", tsat_max, "| other", other)
print("water cp range", out["water_cp_range"])
print("E4:", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in e4.items() if k.startswith("T_") or k == "true_T_out_C"})
for k, v in e4["dHf_sensitivity"].items(): print("  ", k, {a: round(b, 4) for a, b in v.items()})
