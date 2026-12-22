"""Keeping plant AI alive: what upkeep a small plant's models need over three years
(Chmltech Online Journal, Vol. 106, Issue 48; paper A8 of the series "AI for smart manufacturing"). V1, Dec 22 2026.

Question: a small plant has put three models into use, a predictive maintenance model (paper A2), a visual inspection
classifier (A3) and a soft sensor (A4). Over three years, data feeds break, instruments are swapped, the process changes,
inputs drift and the person who built the models may leave. How much of the models' value does each way of looking after
them keep, how often are the models abandoned, and what does the upkeep cost?

Each model is worth V a year to the plant when it works (relative to the method the plant would otherwise use). An
incident lowers that to a fraction (which can be negative, when a wrong output is acted on) until it is noticed and fixed.
The fractions for the inspection classifier and the soft sensor come from the measurements of papers A3 and A4 (read from
their result files); those for predictive maintenance are assumptions.

Incidents (Poisson, per model per year unless said)
  FEED    a data feed breaks (tag renamed, network or software update); half are loud (the output stops visibly), half
          silent (the model runs on stale data)
  SWAP    an instrument or the camera is replaced, recalibrated or moved: a step change in an input
  DRIFT   an input drifts slowly (an instrument, a lamp, a lens): the loss grows over weeks
  CHANGE  the process, product or station changes: the model no longer fits
  LEAVE   the person who built the models leaves (per plant per year); a replacement takes six months to learn them
Upkeep policies
  FORGET  set and forget: problems are found when their consequences show
  REVIEW  a quarterly review of each model's performance
  MONITOR automated checks: data-feed health, input drift and performance against labels as they arrive; the soft sensor
          updates its bias from each lab result automatically; a quarterly review as well
  MANAGED MONITOR plus a runbook and a second trained person, and change control: planned changes are announced, so the
          model is prepared before the change
A model is abandoned when an incident stays unfixed for more than 180 days or when nobody can fix it.

Usage: python3 lifecycle_V1.py         writes results_V1.json (about a minute)
Changelog
  V1 (Dec 22 2026): first issue.
"""
import json, os, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.dirname(HERE)
DAYS = 3 * 365
NRUN = 4000
SEED = 20261222
V = 40000.0                  # value of each model per year when it works (C$), illustrative
RATE = 100.0                 # engineer's time, C$ per hour
MODELS = ["PDM", "INSPECT", "SOFT"]
POLICIES = ["FORGET", "REVIEW", "MONITOR", "MANAGED"]

BASE = dict(
    rate_feed=1.5, rate_swap=1.0, rate_drift=1.0, rate_change=0.5, rate_leave=0.2,
    loud_share=0.5, replace_days=180, abandon_days=180, unfixable=0.4,
    det_loud=14.0, det_silent=150.0, review_every=91, review_catch=0.7,
    mon_feed=1.0, mon_input=7.0, mon_input_catch=0.9, mon_change=14.0, cc_share=0.7,
    fix_feed=3.0, fix_swap=7.0, fix_drift=7.0, fix_change=30.0, fix_cc=5.0, fix_mult_gone=3.0,
    hrs_feed=4.0, hrs_swap=12.0, hrs_drift=12.0, hrs_change=60.0, hrs_mult_gone=2.0,
    review_hrs=4.0, mon_setup_hrs=40.0, mon_triage_hrs_month=2.0, mon_tool=1200.0,
    runbook_hrs=16.0, backup_hrs=24.0, cc_hrs=2.0, drift_days=90.0,
)


# ---------------- value fractions from papers A3 and A4 ----------------
def value_fractions():
    def find(sub, name):                                 # next to this file (download package) or in the journal's models folder
        here = os.path.join(HERE, name)
        return here if os.path.exists(here) else os.path.join(MODELS_DIR, sub, name)
    vi = json.load(open(find("visinspect", "results_V3.json")))["results"]
    nocost = 500.0                                       # cost per 1,000 parts with no inspection (A3)
    def frac(cond, meth="SUP"):
        f = [(nocost - vi[p]["drift"][cond][meth]["cost"]) / (nocost - vi[p]["drift"]["none"][meth]["cost"]) for p in vi]
        return float(np.mean(f)), [float(x) for x in f]
    ins_swap, ins_swap_each = frac("shift_8px_rot3deg")
    ins_change, ins_change_each = frac("brighter_20pct")
    ss = json.load(open(find("softsensor", "results_V2.json")))
    run = ss["learning"]["RUNMEAN"]["45"]["mean"]; pls = ss["learning"]["PLS"]["45"]["mean"]
    tl = np.array(ss["drift"]["timeline"]["none"])
    soft_path = np.clip((run - tl) / (run - pls), -1, 1)   # value of the uncorrected soft sensor day by day of a drift
    soft_end = float(soft_path[-10:].mean())
    F = {
        "PDM": dict(feed_silent=-0.3, swap=0.2, change=0.0, drift_end=0.2, src="assumed"),
        "INSPECT": dict(feed_silent=0.0, swap=ins_swap, change=ins_change, drift_end=ins_change, src="A3: supervised classifier, mean of four products"),
        "SOFT": dict(feed_silent=-0.3, swap=soft_end, change=0.0, drift_end=soft_end, src="A4: PLS soft sensor under instrument drift"),
    }
    info = dict(ins_swap_each=ins_swap_each, ins_change_each=ins_change_each, soft_run=run, soft_pls=pls,
                soft_path=[float(x) for x in soft_path], soft_end=soft_end)
    return F, info


# ---------------- simulation ----------------
def simulate(policy, F, P, rng, nrun=NRUN):
    """Event-driven simulation of three models in one plant over DAYS. Returns per model: value share, abandoned flag,
    upkeep hours, and per run: tooling cost."""
    out = {m: dict(value=np.zeros(nrun), abandoned=np.zeros(nrun, bool), hours=np.zeros(nrun), incidents=np.zeros(nrun),
                   silent_days=np.zeros(nrun)) for m in MODELS}
    tool = np.zeros(nrun); curve = np.zeros(DAYS)
    managed = policy == "MANAGED"; monitor = policy in ("MONITOR", "MANAGED"); review = policy != "FORGET"
    for r in range(nrun):
        # people: builder leaves at a Poisson rate; a replacement learns the models after replace_days
        t_leave = rng.exponential(365 / P["rate_leave"]) if P["rate_leave"] > 0 else np.inf
        def gone(t): return (not managed) and (t_leave <= t < t_leave + P["replace_days"])
        if monitor: tool[r] = P["mon_tool"] * len(MODELS) * DAYS / 365
        for m in MODELS:
            f = F[m]; o = out[m]
            ev = []
            for kind, rate in (("FEED", P["rate_feed"]), ("SWAP", P["rate_swap"]), ("DRIFT", P["rate_drift"]), ("CHANGE", P["rate_change"])):
                n = rng.poisson(rate * DAYS / 365)
                ev += [(float(t), kind) for t in rng.uniform(0, DAYS, n)]
            ev.sort()
            loss = np.zeros(DAYS)                       # value lost each day (1 = the whole day's value)
            hours = 0.0; t_free = 0.0; abandoned_at = None
            for t0, kind in ev:
                if abandoned_at is not None: break
                if t0 < t_free: continue                # merged into the incident in progress
                o["incidents"][r] += 1
                loud = kind == "FEED" and rng.random() < P["loud_share"]
                # value fraction while the incident lasts, as a function of days since it began
                if kind == "FEED": vf = (lambda d: 0.0) if loud else (lambda d, v=f["feed_silent"]: v)
                elif kind == "SWAP": vf = lambda d, v=f["swap"]: v
                elif kind == "CHANGE": vf = lambda d, v=f["change"]: v
                else:
                    if m == "SOFT":
                        path = INFO["soft_path"]; L = len(path)
                        vf = lambda d, p=path, L=L: p[min(int(d), L - 1)]
                    else:
                        vf = lambda d, v=f["drift_end"], T=P["drift_days"]: 1 - (1 - v) * min(d / T, 1.0)
                # detection
                if managed and kind == "CHANGE" and rng.random() < P["cc_share"]:
                    det = 0.0; fix = P["fix_cc"]
                else:
                    if monitor and m == "SOFT" and kind in ("DRIFT", "SWAP"):
                        det = 0.0; fix = 0.0           # automatic bias update from each lab result (A4)
                    elif loud: det = rng.exponential(P["det_loud"])
                    elif monitor and kind == "FEED": det = P["mon_feed"]
                    elif monitor and kind in ("SWAP", "DRIFT") and rng.random() < P["mon_input_catch"]:
                        det = rng.exponential(P["mon_input"])
                    elif monitor and kind == "CHANGE": det = rng.exponential(P["mon_change"])
                    elif review:
                        nxt = (np.floor(t0 / P["review_every"]) + 1) * P["review_every"] - t0
                        while rng.random() > P["review_catch"]: nxt += P["review_every"]
                        det = nxt
                    else: det = rng.exponential(P["det_silent"])
                    fix = P["fix_" + kind.lower()]
                t_det = t0 + det
                hrs = P["hrs_" + kind.lower()] if fix > 0 else 0.0
                if gone(t_det):
                    if rng.random() < P["unfixable"]:
                        abandoned_at = t_det
                    fix *= P["fix_mult_gone"]; hrs *= P["hrs_mult_gone"]
                if managed and kind == "CHANGE" and det == 0.0: hrs = P["hrs_change"] * 0.5
                t_end = t_det + fix
                if abandoned_at is None and t_end - t0 > P["abandon_days"]: abandoned_at = t0 + P["abandon_days"]
                stop = min(t_end, abandoned_at if abandoned_at is not None else np.inf, DAYS)
                for d in range(int(t0), int(np.ceil(stop))):
                    if d >= DAYS: break
                    loss[d] = max(loss[d], 1 - vf(d - t0))
                if not loud and kind != "FEED" or (kind == "FEED" and not loud):
                    o["silent_days"][r] += max(0.0, min(t_det, DAYS) - t0)
                hours += hrs if abandoned_at is None or abandoned_at > t_det else 0.0
                t_free = t_end
            if abandoned_at is not None:
                loss[int(abandoned_at):] = 1.0; o["abandoned"][r] = True
            o["value"][r] = 1 - loss.mean(); curve += (1 - loss) / (nrun * len(MODELS))
            # policy overhead
            years = DAYS / 365
            if review: hours += P["review_hrs"] * 4 * years
            if monitor: hours += P["mon_setup_hrs"] + P["mon_triage_hrs_month"] * 12 * years
            if managed: hours += (P["runbook_hrs"] + P["backup_hrs"]) * years + P["cc_hrs"] * P["rate_change"] * years
            o["hours"][r] = hours
    out["_curve"] = curve
    return out, tool


def summarize(out, tool, value=V, rate=RATE):
    years = DAYS / 365; s = {}
    tot_val = sum(out[m]["value"] for m in MODELS) * value * years
    tot_cost = (sum(out[m]["hours"] for m in MODELS) * rate + tool)
    for m in MODELS:
        o = out[m]
        s[m] = dict(value_share=float(o["value"].mean()), value_share_p10=float(np.percentile(o["value"], 10)),
                    abandoned=float(o["abandoned"].mean()), hours_per_year=float(o["hours"].mean() / years),
                    incidents=float(o["incidents"].mean()), silent_days_per_year=float(o["silent_days"].mean() / years))
    net = (tot_val - tot_cost) / years
    s["ALL"] = dict(value_per_year=float(tot_val.mean() / years), upkeep_per_year=float(tot_cost.mean() / years),
                    net_per_year=float(net.mean()), net_p10=float(np.percentile(net, 10)), net_p90=float(np.percentile(net, 90)),
                    any_abandoned=float(np.mean(np.any([out[m]["abandoned"] for m in MODELS], 0))),
                    value_share=float(np.mean([out[m]["value"].mean() for m in MODELS])))
    return s, net


INFO = {}


def main():
    t0 = time.time()
    F, info = value_fractions(); INFO.update(info)
    print("value fractions", {m: {k: (round(v, 2) if isinstance(v, float) else v) for k, v in F[m].items()} for m in F})
    res = {}; nets = {}
    for pol in POLICIES:
        out, tool = simulate(pol, F, BASE, np.random.default_rng([SEED, POLICIES.index(pol)]))
        res[pol], nets[pol] = summarize(out, tool)
        res[pol]["curve_monthly"] = [float(x) for x in out["_curve"][: 36 * 30].reshape(36, 30).mean(1)]
        a = res[pol]["ALL"]
        print(f"{pol:8s} value share {a['value_share']:.2f} net/yr {a['net_per_year']:,.0f} upkeep/yr {a['upkeep_per_year']:,.0f} "
              f"any abandoned {a['any_abandoned']:.2f} | " + " ".join(f"{m} {res[pol][m]['value_share']:.2f}/{res[pol][m]['abandoned']:.2f}" for m in MODELS)
              + f" ({time.time() - t0:.0f} s)", flush=True)
    # value-scale break-even: net of each policy at several values of V (value enters linearly, so reuse runs)
    scan = {}
    for pol in POLICIES:
        out, tool = simulate(pol, F, BASE, np.random.default_rng([SEED, POLICIES.index(pol)]), nrun=1500)
        scan[pol] = {str(v): summarize(out, tool, value=v)[0]["ALL"]["net_per_year"] for v in (5000, 10000, 20000, 40000, 80000)}
    # sensitivity: one assumption at a time, low and high, on net value per year of each policy (1,500 runs each)
    sens_spec = [("rate_feed", 0.5, 3.0), ("rate_swap", 0.5, 2.0), ("rate_drift", 0.5, 2.0), ("rate_change", 0.25, 1.0),
                 ("rate_leave", 0.0, 0.4), ("det_silent", 60.0, 300.0), ("unfixable", 0.0, 0.8), ("abandon_days", 90, 365),
                 ("fix_change", 15.0, 60.0), ("mon_triage_hrs_month", 1.0, 6.0), ("mon_tool", 0.0, 5000.0)]
    sens = {}
    for key, lo, hi in sens_spec:
        sens[key] = {}
        for lab, val in (("lo", lo), ("hi", hi)):
            P = dict(BASE); P[key] = val
            sens[key][lab] = {}
            for pol in POLICIES:
                out, tool = simulate(pol, F, P, np.random.default_rng([SEED, POLICIES.index(pol), 7]), nrun=1500)
                sens[key][lab][pol] = summarize(out, tool)[0]["ALL"]["net_per_year"]
        print("sens", key, {l: {p: round(v) for p, v in d.items()} for l, d in sens[key].items()}, f"({time.time() - t0:.0f} s)", flush=True)
    # paired differences between policies (same seed per run index is not shared; report bootstrap of mean difference)
    brng = np.random.default_rng(5); diffs = {}
    for a, b in (("MONITOR", "FORGET"), ("REVIEW", "FORGET"), ("MANAGED", "MONITOR"), ("MONITOR", "REVIEW")):
        d = []
        for _ in range(2000):
            i = brng.integers(0, NRUN, NRUN); j = brng.integers(0, NRUN, NRUN)
            d.append(nets[a][i].mean() - nets[b][j].mean())
        diffs[f"{a} - {b}"] = dict(mean=float(nets[a].mean() - nets[b].mean()), lo=float(np.percentile(d, 2.5)), hi=float(np.percentile(d, 97.5)))
    out = dict(version="V1", seed=SEED, runs=NRUN, days=DAYS, value=V, rate=RATE, base=BASE, fractions=F,
               fraction_info={k: v for k, v in info.items() if k != "soft_path"}, soft_path=info["soft_path"],
               results=res, value_scan=scan, sensitivity=sens, sens_spec=sens_spec, diffs=diffs)
    json.dump(out, open(os.path.join(HERE, "results_V1.json"), "w"), indent=1)
    print(f"wrote results_V1.json ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
