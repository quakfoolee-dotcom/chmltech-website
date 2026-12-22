"""Keeping plant AI alive: which upkeep policy pays, and under what assumptions
(Chmltech Online Journal, Vol. 106, Issue 48; paper A8 of the series "AI for smart manufacturing"). V2, Dec 22 2026.

Question: a small plant runs three models, predictive maintenance (paper A2), visual inspection (A3) and a soft sensor (A4).
Over three years data feeds break, instruments are swapped, inputs drift, the process changes and the engineer who built the
models may leave. How much of the models' value does each way of looking after them keep, what does it cost, and which
conclusions survive when all the assumptions are varied together?

Each model is worth V a year when it works. A fault lowers that to a share f until it is noticed and fixed. A few shares are
read from the result files of A3 and A4; the rest, and all rates, delays and hours, are assumptions (see BASE and RANGES).

Faults (Poisson, per model per year; the engineer leaving is per plant)
  FEED    a data feed breaks: half stop the output visibly, half leave the model running on stale data
  SWAP    an instrument or the camera is replaced or moved (a step)
  DRIFT   an input drifts slowly; the loss grows over 90 days
  CHANGE  the process, product or station changes
  LEAVE   the engineer leaves; a replacement needs 180 days to learn the models
The soft sensor is deployed with the automatic bias update that A4 recommends, under every policy: it corrects a swap in about
3 days and follows a drift with almost no loss. (NOBIAS variant: without it.)

How a fault is noticed: the earliest of the routes the policy has
  consequences (every policy)  visible stop: mean 14 days; silent fault: mean 150 days
  quarterly review             each review catches a silent fault with probability 0.7 once at least 10% of value is lost
  freshness alarm              a broken feed, visible or silent, in 1 day
  range alarm                  a swap, or a drift one third developed, in a mean of 7 days, for a share of faults
  performance check            a process change in a mean of 14 days, for models with frequent labels (not maintenance)
Policies
  FORGET   consequences only
  REVIEW   + quarterly review
  KIT      + home-made freshness and range alarms (catching 70%)
  KITCC    KIT + change control (70% of process changes announced, so the refit is prepared in advance)
  MONITOR  REVIEW + a monitoring tool: freshness, range (90%) and performance checks (90%)
  MANAGED  MONITOR + runbook and second trained person + change control (70% of changes announced and prepared)
Dropping a model: once a serious fault (half the value or more) has been noticed, operators wait TOL days for a repair, then
stop using the model. A dropped model is brought back 180 days later with probability P_RESTART, else never.
Upkeep is charged only while a model is in use. All policies see the same faults (common random numbers).

Usage: python3 lifecycle_V2.py         writes results_V2.json (about a minute with numba)
Changelog
  V1 (Dec 22 2026): first issue.
  V2 (Dec 22 2026): rewritten after the red team. Bias-update bug fixed and the update given to every policy; every policy
      notices consequences; overlapping faults kept; the drop clock starts when a fault is noticed, with a severity limit and
      restarts; KIT policy added; upkeep stops when a model is dropped; repeated departures; performance checks not applied
      to predictive maintenance; common random numbers; joint sensitivity over all assumptions.
"""
import json, os, time
import numpy as np
try:
    from numba import njit
except ImportError:                                    # runs without numba, but very slowly
    def njit(*a, **k):
        return (lambda f: f) if not (a and callable(a[0])) else a[0]

HERE = os.path.dirname(os.path.abspath(__file__)); MODELS_DIR = os.path.dirname(HERE)
DAYS = 1095; YEARS = 3.0
NRUN = 4000; NJOINT = 1000; NJOINT_RUN = 300
SEED = 20261222
V = 40000.0; RATE = 100.0
MODELS = ["PDM", "INSPECT", "SOFT"]
KINDS = ["FEED", "SWAP", "DRIFT", "CHANGE"]
MAXE = 16                                              # most faults of one kind per model in three years
# policy flags: review, freshness alarm, range alarm (1 home-made, 2 tool), performance check, people, change control
POL = {"FORGET": (0, 0, 0, 0, 0, 0), "REVIEW": (1, 0, 0, 0, 0, 0), "KIT": (1, 1, 1, 0, 0, 0), "KITCC": (1, 1, 1, 0, 0, 1), "MONITOR": (1, 1, 2, 1, 0, 0),
       "MANAGED": (1, 1, 2, 1, 1, 1)}
EXTRA = {"FRESH": (1, 1, 0, 0, 0, 0), "KIT+PEOPLE": (1, 1, 1, 0, 1, 0), "KITCC+PEOPLE": (1, 1, 1, 0, 1, 1),
         "MONITOR+PEOPLE": (1, 1, 2, 1, 1, 0), "MONITOR+CC": (1, 1, 2, 1, 0, 1)}

BASE = dict(
    rate_feed=1.5, rate_swap=1.0, rate_drift=1.0, rate_change=0.5, rate_leave=0.2, loud_share=0.5, learn_days=180.0,
    det_loud=14.0, det_silent=150.0, review_catch=0.7, range_days=7.0, kit_catch=0.7, tool_catch=0.9, perf_days=14.0, perf_catch=0.9,
    fix_feed=3.0, fix_swap=7.0, fix_drift=7.0, fix_change=30.0, fix_prepared=5.0, cc_share=0.7, gone_mult=3.0, unfixable=0.4,
    tol=60.0, p_restart=0.5, restart_days=180.0,
    hrs_feed=4.0, hrs_swap=12.0, hrs_drift=12.0, hrs_change=60.0, hrs_restart=60.0, gone_hrs_mult=2.0,
    review_hrs=4.0, kit_setup=16.0, kit_month=1.0, tool_setup=40.0, tool_month=2.0, tool_cost=1200.0, people_hrs=40.0, cc_hrs=6.0,
    pdm_swap=0.2, pdm_drift=0.2, pdm_change=0.0, stale=-0.3, ins_stale=0.0, soft_change=0.0,
)
KEYS = list(BASE)
# ranges for the joint and one-at-a-time sensitivity (lo, hi, log-uniform?)
RANGES = {
    "rate_feed": (0.5, 3.0, 1), "rate_swap": (0.5, 2.0, 1), "rate_drift": (0.1, 2.0, 1), "rate_change": (0.25, 1.0, 1), "rate_leave": (0.0, 0.4, 0),
    "det_silent": (30.0, 300.0, 1), "review_catch": (0.5, 0.95, 0), "kit_catch": (0.4, 0.9, 0), "tool_catch": (0.7, 0.98, 0),
    "fix_change": (15.0, 60.0, 1), "unfixable": (0.0, 0.8, 0), "tol": (30.0, 180.0, 1), "p_restart": (0.0, 1.0, 0),
    "kit_month": (0.25, 3.0, 1), "tool_month": (1.0, 6.0, 1), "tool_cost": (0.0, 5000.0, 0), "people_hrs": (15.0, 60.0, 0),
    "cc_share": (0.3, 0.9, 0), "cc_hrs": (2.0, 20.0, 1), "stale": (-0.6, 0.0, 0), "pdm_swap": (0.0, 0.6, 0), "pdm_drift": (0.0, 0.6, 0),
}
I = {k: i for i, k in enumerate(KEYS)}


def fractions():
    """Shares of value left, from the result files of A3 (supervised classifier, mean of four products, against no inspection)
    and A4 (error against the running mean of lab results; value taken as linear in the error)."""
    def find(sub, name, local):                          # the copy in the download package, else the journal's models folder
        here = os.path.join(HERE, local)
        return here if os.path.exists(here) else os.path.join(MODELS_DIR, sub, name)
    vi = json.load(open(find("visinspect", "results_V3.json", "a3_visual_inspection_results.json")))["results"]; no = 500.0
    def each(cond): return [(no - vi[p]["drift"][cond]["SUP"]["cost"]) / (no - vi[p]["drift"]["none"]["SUP"]["cost"]) for p in vi]
    ss = json.load(open(find("softsensor", "results_V2.json", "a4_soft_sensor_results.json")))
    run, pls = ss["learning"]["RUNMEAN"]["45"]["mean"], ss["learning"]["PLS"]["45"]["mean"]
    tl = np.array(ss["drift"]["timeline"]["none"])
    return dict(ins_moved=float(np.mean(each("shift_8px_rot3deg"))), ins_light=float(np.mean(each("brighter_20pct"))),
                ins_moved_each=each("shift_8px_rot3deg"), ins_light_each=each("brighter_20pct"),
                soft_nobias=float(np.clip((run - tl[-10:]) / (run - pls), -1, 1).mean()),
                soft_bias=float(min(1.0, (run - ss["drift"]["rules"]["bias"]) / (run - pls))))


def draws(n, seed):
    rng = np.random.default_rng(seed)
    return (rng.exponential(1.0, (n, 3, 4, MAXE)), rng.random((n, 3, 4, MAXE, 20)), rng.exponential(1.0, (n, 8)), rng.random((n, 3, 8)))


@njit(cache=True)
def level(m, kind, loud, age, p, fr, nobias):
    """Share of value left at `age` days into a fault. fr = ins_moved, ins_light, soft_nobias, soft_bias."""
    if kind == 0:
        if loud: return 0.0
        return p[IS_stale] if m != 1 else p[IS_ins_stale]
    ramp = min(age / 90.0, 1.0)
    if m == 0:
        if kind == 1: return p[IS_pdm_swap]
        if kind == 2: return 1 - (1 - p[IS_pdm_drift]) * ramp
        return p[IS_pdm_change]
    if m == 1:
        if kind == 1: return fr[0]
        if kind == 2: return 1 - (1 - fr[1]) * ramp
        return fr[1]
    if kind == 1: return fr[2]
    if kind == 2: return 1 - (1 - (fr[2] if nobias else fr[3])) * ramp
    return p[IS_soft_change]


@njit(cache=True)
def sim(pol, p, fr, G, U, GL, UR, nobias):
    """One plant-policy at a time. Returns value share, hours, months in use, times dropped, in use at the end, loss by cause
    (undetected, under repair, out of use), and the mean daily value curve."""
    n = G.shape[0]
    val = np.zeros((n, 3)); hrs = np.zeros((n, 3)); use = np.zeros((n, 3)); drop = np.zeros((n, 3)); alive = np.ones((n, 3))
    cause = np.zeros((n, 3)); curve = np.zeros(DAYS)
    rates = (p[IS_rate_feed], p[IS_rate_swap], p[IS_rate_drift], p[IS_rate_change])
    fixd = (p[IS_fix_feed], p[IS_fix_swap], p[IS_fix_drift], p[IS_fix_change])
    fixh = (p[IS_hrs_feed], p[IS_hrs_swap], p[IS_hrs_drift], p[IS_hrs_change])
    review, fresh, rang, perf, people, cc = pol
    for r in range(n):
        lv = np.full(8, 1e9); t = 0.0                   # departures; the clock restarts once the replacement has learned
        if p[IS_rate_leave] > 0:
            for j in range(8):
                t += GL[r, j] * 365 / p[IS_rate_leave]; lv[j] = t; t += p[IS_learn_days]
        for m in range(3):
            T0 = np.empty(4 * MAXE); K = np.empty(4 * MAXE, np.int64); J = np.empty(4 * MAXE, np.int64); c = 0
            for k in range(4):
                t = 0.0
                for j in range(MAXE):
                    t += G[r, m, k, j] * 365 / rates[k]
                    if t >= DAYS: break
                    T0[c] = t; K[c] = k; J[c] = j; c += 1
            order = np.argsort(T0[:c])
            v = np.ones(DAYS); why = np.zeros(DAYS, np.int64)
            pos = 0; start = 0.0; h = 0.0; nd = 0
            while start < DAYS:
                D = 1e9; first = pos
                S = np.empty(c); N = np.empty(c); E = np.empty(c); Q = np.empty(c, np.int64); q = 0
                while pos < c:
                    e = order[pos]; t0 = T0[e]
                    if t0 >= min(D, DAYS): break
                    pos += 1
                    if t0 < start: continue
                    k = K[e]; u = U[r, m, k, J[e]]; loud = k == 0 and u[0] < p[IS_loud_share]
                    S[q] = t0; Q[q] = e
                    if m == 2 and not nobias and (k == 1 or k == 2):          # bias update corrects itself
                        N[q] = t0; E[q] = t0 + (3.0 if k == 1 else 90.0); q += 1; continue
                    if k == 3 and cc and u[1] < p[IS_cc_share]:               # announced change, refit prepared
                        N[q] = t0; E[q] = t0 + p[IS_fix_prepared]; h += fixh[3] * 0.5; q += 1; continue
                    d = -np.log(1 - u[2]) * (p[IS_det_loud] if loud else p[IS_det_silent])
                    if review and not loud:
                        rv = (np.floor(t0 / 91.0) + 1) * 91.0
                        for i in range(10):
                            if 1 - level(m, k, loud, rv - t0, p, fr, nobias) >= 0.1 and u[3 + i] < p[IS_review_catch]:
                                d = min(d, rv - t0); break
                            rv += 91.0
                    if fresh and k == 0: d = min(d, 1.0)
                    if rang and (k == 1 or k == 2) and u[14] < (p[IS_kit_catch] if rang == 1 else p[IS_tool_catch]):
                        d = min(d, (30.0 if k == 2 else 0.0) - np.log(1 - u[15]) * p[IS_range_days])
                    if perf and k == 3 and m != 0 and u[16] < p[IS_perf_catch]:
                        d = min(d, -np.log(1 - u[17]) * p[IS_perf_days])
                    tn = t0 + d; fx = fixd[k]; hh = fixh[k]; te = tn + fx
                    if not people:
                        for j in range(8):
                            if lv[j] <= tn < lv[j] + p[IS_learn_days]:
                                ready = lv[j] + p[IS_learn_days] + fx
                                if u[18] < p[IS_unfixable]: te = ready
                                else: te = min(tn + fx * p[IS_gone_mult], ready); hh *= p[IS_gone_hrs_mult]
                    N[q] = tn; E[q] = te; q += 1
                    if tn < DAYS: h += hh
                    if te > tn + p[IS_tol] and 1 - level(m, k, loud, tn + p[IS_tol] - t0, p, fr, nobias) >= 0.5:
                        D = min(D, tn + p[IS_tol])
                stop = min(D, float(DAYS))
                for i in range(q):
                    e = Q[i]; k = K[e]; loud = k == 0 and U[r, m, k, J[e], 0] < p[IS_loud_share]
                    a = int(round(S[i])); b = int(round(min(E[i], stop)))
                    for day in range(a, min(b, DAYS)):
                        x = level(m, k, loud, day - S[i] + 0.5, p, fr, nobias)
                        if x < v[day]:
                            v[day] = x; why[day] = 1 if (day < N[i] and not loud) else 2
                use[r, m] += stop - start
                if D >= DAYS: break
                nd += 1
                back = 1e9
                if UR[r, m, min(nd - 1, 7)] < p[IS_p_restart]:
                    back = D + p[IS_restart_days]
                    if not people:
                        for j in range(8):
                            if lv[j] <= back < lv[j] + p[IS_learn_days]: back = lv[j] + p[IS_learn_days]
                for day in range(int(round(D)), min(int(round(min(back, 1e6))), DAYS)):
                    v[day] = 0.0; why[day] = 3
                if back >= DAYS:
                    alive[r, m] = 0.0; break
                h += p[IS_hrs_restart]; start = back
            y = use[r, m] / 365
            if review: h += p[IS_review_hrs] * 4 * y
            if rang == 1 or (fresh and rang == 0): h += p[IS_kit_setup] + p[IS_kit_month] * 12 * y
            if rang == 2: h += p[IS_tool_setup] + p[IS_tool_month] * 12 * y
            if people: h += p[IS_people_hrs] * y
            if cc: h += p[IS_cc_hrs] * y
            val[r, m] = v.mean(); hrs[r, m] = h; drop[r, m] = nd
            for day in range(DAYS):
                curve[day] += v[day]
                if why[day]: cause[r, why[day] - 1] += (1 - v[day]) / (3 * DAYS)
    return val, hrs, use / DAYS, drop, alive, cause, curve / (3 * n)


for _k, _i in I.items(): globals()["IS_" + _k] = _i


def vec(P): return np.array([float(P[k]) for k in KEYS])


def run(pol, P, F, Z, nobias=False):
    fr = np.array([F["ins_moved"], F["ins_light"], F["soft_nobias"], F["soft_bias"]])
    flags = {**POL, **EXTRA}[pol]
    val, hrs, use, drop, alive, cause, curve = sim(flags, vec(P), fr, *Z, nobias)
    tool = (use.sum(1) * P["tool_cost"]) if flags[2] == 2 else np.zeros(len(val))
    return dict(val=val, hrs=hrs, use=use, drop=drop, alive=alive, cause=cause, curve=curve, cost=hrs.sum(1) / YEARS * RATE + tool)


def net(o, value=V): return o["val"].sum(1) * value - o["cost"]


def summary(o, value=V):
    x = net(o, value)
    return dict(value_share=float(o["val"].mean()), value_by_model=[float(a) for a in o["val"].mean(0)],
                dropped_by_model=[float(a) for a in (o["drop"] > 0).mean(0)], any_dropped=float((o["drop"] > 0).any(1).mean()),
                out_at_end=float((o["alive"] == 0).any(1).mean()), hours=float(o["hrs"].sum(1).mean() / YEARS), cost=float(o["cost"].mean()),
                net=float(x.mean()), net_se=float(x.std() / np.sqrt(len(x))), p10=float(np.percentile(x, 10)), p90=float(np.percentile(x, 90)),
                cause=[float(a) for a in o["cause"].mean(0)], monthly=[float(a) for a in o["curve"][:1080].reshape(36, 30).mean(1)])


def pair(a, b):
    d = net(a) - net(b)
    return dict(mean=float(d.mean()), se=float(d.std() / np.sqrt(len(d))), positive=float((d > 0).mean()))


def main():
    t0 = time.time(); F = fractions(); Z = draws(NRUN, SEED); names = list(POL)
    print({k: (round(v, 3) if isinstance(v, float) else [round(a, 2) for a in v]) for k, v in F.items()})
    O = {k: run(k, BASE, F, Z) for k in {**POL, **EXTRA}}
    res = {k: summary(o) for k, o in O.items()}
    for k, s in res.items():
        print(f"{k:15s} value {s['value_share']:.2f} {[round(a, 2) for a in s['value_by_model']]} dropped {s['any_dropped']:.2f} h {s['hours']:.0f} "
              f"cost {s['cost']:.0f} net {s['net']:.0f} (se {s['net_se']:.0f}) p10 {s['p10']:.0f} cause {[round(a, 3) for a in s['cause']]}")
    pairs = {f"{a} - {b}": pair(O[a], O[b]) for a, b in (("REVIEW", "FORGET"), ("KIT", "REVIEW"), ("KIT", "FRESH"), ("FRESH", "REVIEW"), ("MONITOR", "KIT"),
             ("MANAGED", "MONITOR"), ("MANAGED", "KIT"), ("MONITOR", "FORGET"), ("KIT", "FORGET"), ("KIT+PEOPLE", "KIT"), ("KITCC", "KIT"), ("KITCC", "REVIEW"), ("KITCC", "FORGET"), ("MONITOR", "KITCC"), ("MANAGED", "KITCC"), ("KITCC+PEOPLE", "KITCC"),
             ("MONITOR+PEOPLE", "MONITOR"), ("MONITOR+CC", "MONITOR"))}
    vs = [5000, 10000, 20000, 40000, 80000]
    scan = {k: {str(v): float(net(O[k], v).mean()) for v in vs} for k in names}
    # crossover values of V (net is linear in V)
    cross = {}
    for a, b in (("REVIEW", "FORGET"), ("KIT", "FORGET"), ("KIT", "REVIEW"), ("MONITOR", "KIT"), ("MANAGED", "KIT"), ("MANAGED", "MONITOR"),
                 ("KITCC", "FORGET"), ("KITCC", "REVIEW"), ("MANAGED", "KITCC")):
        dv = O[a]["val"].sum(1).mean() - O[b]["val"].sum(1).mean(); dc = O[a]["cost"].mean() - O[b]["cost"].mean()
        cross[f"{a} - {b}"] = float(dc / dv)
    # rule variants
    variants = {}
    for lab, ch, nb in (("Base case", {}, False), ("Models are never dropped", dict(tol=1e6), False), ("Dropped models never return", dict(p_restart=0.0), False),
                        ("Operators wait 30 days, not 60", dict(tol=30.0), False), ("Silent faults show in 30 days", dict(det_silent=30.0), False),
                        ("Silent faults show in 300 days", dict(det_silent=300.0), False), ("Engineer never leaves", dict(rate_leave=0.0), False),
                        ("Soft sensor without its bias update", {}, True)):
        P = {**BASE, **ch}; o = {k: run(k, P, F, Z, nb) for k in names}
        variants[lab] = {k: dict(net=float(net(o[k]).mean()), value=float(o[k]["val"].mean())) for k in names}
        print(lab, {k: (round(a["net"] / 1000, 1), round(a["value"], 2)) for k, a in variants[lab].items()})
    # one at a time
    Z1 = draws(1500, [SEED, 1]); sens = {}
    for key, (lo, hi, _) in RANGES.items():
        sens[key] = {}
        for lab, x in (("lo", lo), ("hi", hi)):
            P = {**BASE, key: x}; sens[key][lab] = {k: float(net(run(k, P, F, Z1)).mean()) for k in names}
    sens["_base"] = {k: float(net(run(k, BASE, F, Z1)).mean()) for k in names}
    print(f"one at a time done ({time.time() - t0:.0f} s)", flush=True)
    # joint: all assumptions at once
    rng = np.random.default_rng([SEED, 2]); Z2 = draws(NJOINT_RUN, [SEED, 3])
    X = np.zeros((NJOINT, len(RANGES))); VAL = np.zeros((NJOINT, len(names))); COST = np.zeros((NJOINT, len(names))); P10 = np.zeros((NJOINT, len(names)))
    for i in range(NJOINT):
        P = dict(BASE)
        for j, (key, (lo, hi, lg)) in enumerate(RANGES.items()):
            u = rng.random(); X[i, j] = P[key] = float(np.exp(np.log(lo) + u * np.log(hi / lo)) if lg else lo + u * (hi - lo))
        for a, k in enumerate(names):
            o = run(k, P, F, Z2); VAL[i, a] = o["val"].sum(1).mean(); COST[i, a] = o["cost"].mean(); P10[i, a] = np.percentile(net(o), 10)
    NET = VAL * V - COST
    joint = dict(draws=NJOINT, plants=NJOINT_RUN, best={str(v): [float(np.mean(np.argmax(VAL * v - COST, 1) == a)) for a in range(len(names))] for v in vs},
                 best_p10=[float(np.mean(np.argmax(P10, 1) == a)) for a in range(len(names))],
                 value_order=float(np.mean(np.all(np.diff(VAL[:, [0, 1, 2, 4, 5]], axis=1) > -1e-9, axis=1))),
                 net_range={k: [float(x) for x in np.percentile(NET[:, a], [5, 50, 95])] for a, k in enumerate(names)},
                 value_range={k: [float(x) for x in np.percentile(VAL[:, a] / 3, [5, 50, 95])] for a, k in enumerate(names)}, diffs={}, regret={})
    for a, b in (("REVIEW", "FORGET"), ("KIT", "FORGET"), ("KIT", "REVIEW"), ("MONITOR", "KIT"), ("MANAGED", "KIT"), ("MANAGED", "MONITOR"), ("MONITOR", "FORGET"), ("MONITOR", "REVIEW"),
                 ("KITCC", "KIT"), ("KITCC", "REVIEW"), ("KITCC", "FORGET"), ("MONITOR", "KITCC"), ("MANAGED", "KITCC")):
        d = NET[:, names.index(a)] - NET[:, names.index(b)]
        rk = [abs(np.corrcoef(np.argsort(np.argsort(X[:, j])), np.argsort(np.argsort(d)))[0, 1]) for j in range(X.shape[1])]
        top = sorted(zip(rk, RANGES), reverse=True)[:4]
        joint["diffs"][f"{a} - {b}"] = dict(positive=float((d > 0).mean()), q=[float(x) for x in np.percentile(d, [5, 50, 95])], drivers=[[k, float(x)] for x, k in top])
    for a, k in enumerate(names):
        rg = NET.max(1) - NET[:, a]; joint["regret"][k] = dict(mean=float(rg.mean()), p95=float(np.percentile(rg, 95)))
    print(json.dumps({k: joint[k] for k in ("best", "best_p10", "value_order", "value_range", "diffs", "regret")}, indent=0))
    out = dict(version="V2", seed=SEED, runs=NRUN, value=V, rate=RATE, base=BASE, ranges={k: list(x) for k, x in RANGES.items()}, policies=names,
               fractions=F, results=res, pairs=pairs, value_scan=scan, crossover=cross, variants=variants, sensitivity=sens, joint=joint)
    json.dump(out, open(os.path.join(HERE, "results_V2.json"), "w"), indent=1)
    print("pairs", {k: (round(x["mean"]), round(x["se"]), round(x["positive"], 2)) for k, x in pairs.items()}); print("cross", {k: round(x) for k, x in cross.items()})
    print(f"wrote results_V2.json ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
