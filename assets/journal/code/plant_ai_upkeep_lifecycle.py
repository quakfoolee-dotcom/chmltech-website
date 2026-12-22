"""Keeping plant AI alive: which kinds of upkeep pay, and under what assumptions
(Chmltech Online Journal, Vol. 106, Issue 48; paper A8 of the series "AI for smart manufacturing"). V3, Dec 22 2026.

A small plant runs three models for three years: predictive maintenance (paper A2), visual inspection (A3) and a soft sensor
(A4). Faults lower a model's value until they are noticed and repaired. Upkeep is made of four building blocks, and every
combination is run (2 x 3 x 2 x 2 = 24), plus one policy with no repairs at all:
  R  quarterly review: catches a silent fault with a given chance once at least 10% of value is lost; finds lapsed alarms
  A  home-made alarms: freshness (a broken feed in a day) and range (a share of swaps and drifts); they can lapse unnoticed
  T  monitoring tool: the same alarms with a higher catch rate, no lapse, and a check against labels that catches process
     changes (not for predictive maintenance, whose labels are too rare); costs a yearly price
  C  change control: a share of process changes is announced, so nobody has to notice them; for a share of those the refit
     can be prepared in advance
  P  second trained person and runbook: repairs do not slow down when the engineer leaves
  RETIRE  no upkeep and no repairs; the model is switched off when a serious fault is noticed
A policy is named by its blocks, for example "AC" or "RACP"; "0" means repairs only (set and forget).

Every fault is noticed in the end by its consequences. A serious fault (half the value or more) that stays unrepaired for
TOL days after it was noticed gets the model dropped; some dropped models return. All policies meet the same faults.
All the inputs in BASE are assumptions except the four shares marked A3/A4. All of them are varied in the joint test (RANGES).

Usage: python3 lifecycle_V3.py         writes results_V3.json (about ten minutes on two cores with numba)
Changelog
  V1, V2 (Dec 22 2026): see README_CHANGELOG.md.
  V3 (Dec 22 2026): after the second red team. All combinations of the building blocks and a no-repair policy; every input
      varied in the joint test, with ranges centred on the base case; equal alarm hours for home-made alarms and the tool;
      home-made alarms can lapse; only some announced changes allow a prepared refit; hours doubled for every repair while
      the engineer's post is empty; worst 5% and 1% reported.
"""
import itertools, json, os, time
from multiprocessing import Pool
import numpy as np
try:
    from numba import njit
except ImportError:
    def njit(*a, **k):
        return (lambda f: f) if not (a and callable(a[0])) else a[0]

HERE = os.path.dirname(os.path.abspath(__file__)); MODELS_DIR = os.path.dirname(HERE)
DAYS = 1095; YEARS = 3.0; NRUN = 6000; NJOINT = 1000; NJOINT_RUN = 300; SEED = 20261222; V = 40000.0; MAXE = 16
VS = [5000, 10000, 20000, 40000, 80000]


def shares():
    """Shares of value left, from the result files of A3 (supervised classifier, mean of four products, against no inspection)
    and A4 (value taken as linear in the error, against the running mean of lab results)."""
    def find(sub, name, local):
        here = os.path.join(HERE, local); return here if os.path.exists(here) else os.path.join(MODELS_DIR, sub, name)
    vi = json.load(open(find("visinspect", "results_V3.json", "a3_visual_inspection_results.json")))["results"]; no = 500.0
    def each(c): return [(no - vi[p]["drift"][c]["SUP"]["cost"]) / (no - vi[p]["drift"]["none"]["SUP"]["cost"]) for p in vi]
    ss = json.load(open(find("softsensor", "results_V2.json", "a4_soft_sensor_results.json")))
    run, pls = ss["learning"]["RUNMEAN"]["45"]["mean"], ss["learning"]["PLS"]["45"]["mean"]; tl = np.array(ss["drift"]["timeline"]["none"])
    return dict(ins_moved=float(np.mean(each("shift_8px_rot3deg"))), ins_light=float(np.mean(each("brighter_20pct"))), ins_light_each=each("brighter_20pct"),
                soft_swap=float(np.clip((run - tl[-10:]) / (run - pls), -1, 1).mean()), soft_drift=float(min(1.0, (run - ss["drift"]["rules"]["bias"]) / (run - pls))))


SH = shares()
# name: (base, low, high, log-uniform)
IN = {
    "rate_feed": (1.2, .5, 3, 1), "rate_swap": (1, .5, 2, 1), "rate_drift": (.5, .125, 2, 1), "rate_change": (.5, .25, 1, 1), "rate_leave": (.2, 0, .4, 0),
    "loud_share": (.5, .2, .8, 0), "learn_days": (180, 90, 360, 1), "det_loud": (14, 7, 28, 1), "det_silent": (100, 30, 300, 1),
    "review_catch": (.7, .45, .95, 0), "alarm_days": (7, 3.5, 14, 1), "kit_catch": (.7, .5, .9, 0), "tool_catch": (.85, .7, 1, 0),
    "perf_days": (14, 7, 28, 1), "perf_catch": (.85, .7, 1, 0), "kit_lapse": (.2, .05, .8, 1),
    "fix_feed": (3, 1.5, 6, 1), "fix_swap": (7, 3.5, 14, 1), "fix_change": (30, 15, 60, 1), "fix_prep": (5, 2.5, 10, 1),
    "cc_share": (.7, .4, 1, 0), "prep_share": (.4, 0, .8, 0), "prep_hours": (.5, .25, 1, 1), "gone_mult": (3, 1.5, 6, 1), "wait_share": (.4, 0, .8, 0),
    "tol": (60, 30, 120, 1), "p_restart": (.5, 0, 1, 0), "restart_days": (180, 90, 360, 1),
    "hrs_feed": (4, 2, 8, 1), "hrs_swap": (12, 6, 24, 1), "hrs_change": (60, 30, 120, 1), "gone_hrs": (2, 1, 4, 1),
    "rate_hour": (100, 60, 170, 1), "review_hrs": (4, 2, 8, 1), "alarm_setup": (16, 8, 32, 1), "tool_setup": (40, 20, 80, 1),
    "kit_month": (1.5, .5, 4.5, 1), "tool_month": (1.5, .5, 4.5, 1), "tool_price": (1200, 300, 4800, 1), "people_hrs": (40, 20, 80, 1), "cc_hrs": (6, 2, 18, 1),
    "stale": (-.3, -.6, 0, 0), "ins_stale": (0, -.3, .3, 0), "pdm_swap": (.2, 0, .4, 0), "pdm_drift": (.2, 0, .4, 0), "pdm_change": (0, 0, .4, 0), "soft_change": (0, 0, .4, 0),
    "ins_moved": (SH["ins_moved"], .8, .98, 0), "ins_light": (SH["ins_light"], .25, .97, 0), "soft_swap": (SH["soft_swap"], 0, .4, 0), "soft_drift": (SH["soft_drift"], .95, 1, 0),
}
KEYS = list(IN); BASE = {k: float(v[0]) for k, v in IN.items()}
for _i, _k in enumerate(KEYS): globals()["I_" + _k] = _i
POL = {"RETIRE": (0, 0, 0, 0, 1)}
for r_, a_, c_, p_ in itertools.product((0, 1), (0, 1, 2), (0, 1), (0, 1)):
    POL[("R" * r_ + ["", "A", "T"][a_] + "C" * c_ + "P" * p_) or "0"] = (r_, a_, c_, p_, 0)
NAMES = list(POL)


def draws(n, seed):
    g = np.random.default_rng(seed)
    return g.exponential(1.0, (n, 3, 4, MAXE)), g.random((n, 3, 4, MAXE, 20)), g.exponential(1.0, (n, 8)), g.random((n, 3, 8)), g.exponential(1.0, (n, 3, 64))


@njit(cache=True)
def level(m, k, loud, age, p):
    """Share of value left `age` days into a fault of kind k (0 feed, 1 swap, 2 drift, 3 change) on model m."""
    if k == 0:
        if loud: return 0.0
        return p[I_ins_stale] if m == 1 else p[I_stale]
    if k == 1: return (p[I_pdm_swap], p[I_ins_moved], p[I_soft_swap])[m]
    if k == 2: return 1 - (1 - (p[I_pdm_drift], p[I_ins_light], p[I_soft_drift])[m]) * min(age / 90.0, 1.0)
    return (p[I_pdm_change], p[I_ins_light], p[I_soft_change])[m]


@njit(cache=True)
def sim(pol, p, G, U, GL, UR, GA):
    review, alarm, cc, people, retire = pol; n = G.shape[0]
    val = np.zeros((n, 3)); hrs = np.zeros((n, 3)); use = np.zeros((n, 3)); drop = np.zeros((n, 3)); curve = np.zeros(DAYS); hidden = np.zeros(n)
    rates = (p[I_rate_feed], p[I_rate_swap], p[I_rate_drift], p[I_rate_change]); fixd = (p[I_fix_feed], p[I_fix_swap], p[I_fix_swap], p[I_fix_change])
    fixh = (p[I_hrs_feed], p[I_hrs_swap], p[I_hrs_swap], p[I_hrs_change])
    for r in range(n):
        lv = np.full(8, 1e9); t = 0.0
        if p[I_rate_leave] > 0:
            for j in range(8): t += GL[r, j] * 365 / p[I_rate_leave]; lv[j] = t; t += p[I_learn_days]
        for m in range(3):
            T0 = np.empty(4 * MAXE); K = np.empty(4 * MAXE, np.int64); J = np.empty(4 * MAXE, np.int64); c = 0
            for k in range(4):
                t = 0.0
                for j in range(MAXE):
                    t += G[r, m, k, j] * 365 / rates[k]
                    if t >= DAYS: break
                    T0[c] = t; K[c] = k; J[c] = j; c += 1
            order = np.argsort(T0[:c]); v = np.ones(DAYS); hid = np.zeros(DAYS); pos = 0; start = 0.0; h = 0.0; nd = 0
            gap = 365 / p[I_kit_lapse]; ia = 0; Lp = GA[r, m, 0] * gap; Lb = (np.floor(Lp / 91.0) + 1) * 91.0 if review else 1e9    # alarms lapse, and are found
            while start < DAYS:
                D = 1e9; S = np.empty(c); N = np.empty(c); E = np.empty(c); Q = np.empty(c, np.int64); q = 0
                while pos < c:
                    e = order[pos]; t0 = T0[e]
                    if t0 >= min(D, float(DAYS)): break
                    pos += 1
                    if t0 < start: continue
                    k = K[e]; u = U[r, m, k, J[e]]; loud = k == 0 and u[0] < p[I_loud_share]; S[q] = t0; Q[q] = e
                    if m == 2 and (k == 1 or k == 2):                         # bias update corrects itself
                        N[q] = t0; E[q] = t0 + (3.0 if k == 1 else 90.0); q += 1; continue
                    d = -np.log(1 - u[2]) * (p[I_det_loud] if loud else p[I_det_silent]); fx = fixd[k]; hh = fixh[k]
                    if review and not loud:
                        rv = (np.floor(t0 / 91.0) + 1) * 91.0
                        for i in range(10):
                            if 1 - level(m, k, loud, rv - t0, p) >= 0.1 and u[3 + i] < p[I_review_catch]: d = min(d, rv - t0); break
                            rv += 91.0
                    off = False
                    if alarm == 1:
                        while t0 >= Lb: ia = min(ia + 1, 63); Lp = Lb + GA[r, m, ia] * gap; Lb = (np.floor(Lp / 91.0) + 1) * 91.0 if review else 1e9
                        off = t0 >= Lp
                    if alarm and not off:
                        if k == 0: d = min(d, 1.0)
                        elif k < 3 and u[14] < (p[I_kit_catch] if alarm == 1 else p[I_tool_catch]):
                            d = min(d, (30.0 if k == 2 else 0.0) - np.log(1 - u[15]) * p[I_alarm_days])
                    if alarm == 2 and k == 3 and m != 0 and u[16] < p[I_perf_catch]: d = min(d, -np.log(1 - u[17]) * p[I_perf_days])
                    if cc and k == 3 and u[1] < p[I_cc_share]:                # announced: noticed at once, sometimes prepared
                        d = 0.0
                        if u[13] < p[I_prep_share]: fx = p[I_fix_prep]; hh *= p[I_prep_hours]
                    tn = t0 + d; N[q] = tn
                    if off and not review and k < 3: Lb = min(Lb, tn)          # a missed fault shows that the alarm had lapsed
                    if retire:
                        E[q] = 1e9; q += 1
                        if 1 - level(m, k, loud, max(d, 90.0), p) >= 0.5: D = min(D, max(tn, t0 + 60.0) if k == 2 else tn)
                        continue
                    te = tn + fx
                    if not people:
                        for j in range(8):
                            if lv[j] <= tn < lv[j] + p[I_learn_days]:
                                ready = lv[j] + p[I_learn_days] + fx; hh *= p[I_gone_hrs]
                                te = ready if u[18] < p[I_wait_share] else min(tn + fx * p[I_gone_mult], ready)
                    E[q] = te; q += 1
                    if tn < DAYS: h += hh
                    if te > tn + p[I_tol] and 1 - level(m, k, loud, tn + p[I_tol] - t0, p) >= 0.5: D = min(D, tn + p[I_tol])
                stop = min(D, float(DAYS))
                for i in range(q):
                    e = Q[i]; k = K[e]; loud = k == 0 and U[r, m, k, J[e], 0] < p[I_loud_share]
                    for day in range(int(round(S[i])), min(int(round(min(E[i], stop))), DAYS)):
                        x = level(m, k, loud, day - S[i] + 0.5, p)
                        if x < v[day]: v[day] = x; hid[day] = 1.0 if (day < N[i] and not loud) else 0.0
                use[r, m] += stop - start
                if D >= DAYS: break
                nd += 1; back = 1e9
                if not retire and UR[r, m, min(nd - 1, 7)] < p[I_p_restart]:
                    back = D + p[I_restart_days]
                    if not people:
                        for j in range(8):
                            if lv[j] <= back < lv[j] + p[I_learn_days]: back = lv[j] + p[I_learn_days]
                for day in range(int(round(D)), min(int(round(min(back, 1e6))), DAYS)): v[day] = 0.0; hid[day] = 0.0
                if back >= DAYS: break
                h += p[I_hrs_change]; start = back
            y = use[r, m] / 365
            if review: h += p[I_review_hrs] * 4 * y
            if alarm == 1: h += p[I_alarm_setup] + p[I_kit_month] * 12 * y
            if alarm == 2: h += p[I_tool_setup] + p[I_tool_month] * 12 * y
            if people: h += p[I_people_hrs] * y
            if cc: h += p[I_cc_hrs] * y
            val[r, m] = v.mean(); hrs[r, m] = h; drop[r, m] = nd
            for day in range(DAYS):
                curve[day] += v[day]; hidden[r] += hid[day] * (1 - v[day]) / (3 * DAYS)
    return val, hrs, use / DAYS, drop, curve / (3 * n), hidden


def run(pol, P, Z):
    p = np.array([float(P[k]) for k in KEYS]); val, hrs, use, drop, curve, hidden = sim(POL[pol], p, *Z)
    cost = hrs.sum(1) / YEARS * P["rate_hour"] + (use.sum(1) * P["tool_price"] if POL[pol][1] == 2 else 0.0)
    return dict(val=val, hrs=hrs, drop=drop, curve=curve, hidden=hidden, cost=cost)


def net(o, v=V): return o["val"].sum(1) * v - o["cost"]


def summary(o):
    x = net(o)
    return dict(value=float(o["val"].mean()), by_model=[float(a) for a in o["val"].mean(0)], dropped=float((o["drop"] > 0).any(1).mean()), hours=float(o["hrs"].sum(1).mean() / YEARS),
                cost=float(o["cost"].mean()), net=float(x.mean()), p05=float(np.percentile(x, 5)), p01=float(np.percentile(x, 1)), hidden_share=float(o["hidden"].mean() / max(1 - o["val"].mean(), 1e-9)),
                net_by_v={str(v): float(net(o, v).mean()) for v in VS}, monthly=[float(a) for a in o["curve"][:1080].reshape(36, 30).mean(1)])


def joint_one(i):
    g = np.random.default_rng([SEED, 2, i]); P = {}
    for k, (_, lo, hi, lg) in IN.items():
        u = g.random(); P[k] = float(np.exp(np.log(lo) + u * np.log(hi / lo)) if lg else lo + u * (hi - lo))
    Z = draws(NJOINT_RUN, [SEED, 3, i]); a = [run(k, P, Z) for k in NAMES]
    return [P[k] for k in KEYS], [float(o["val"].sum(1).mean()) for o in a], [float(o["cost"].mean()) for o in a], [float(np.percentile(net(o), 5)) for o in a]


def q3(x): return [float(a) for a in np.percentile(x, [5, 50, 95])]


def main():
    t0 = time.time(); Z = draws(NRUN, SEED); O = {k: run(k, BASE, Z) for k in NAMES}; res = {k: summary(o) for k, o in O.items()}
    se = max(float((net(O[a]) - net(O[b])).std() / np.sqrt(NRUN)) for a in ("AC", "0", "RAC", "TC") for b in ("ACP", "0", "R", "RTCP", "RETIRE"))
    test = {"Base case": {}, "Silent faults show in 30 days": dict(det_silent=30), "Silent faults show in 300 days": dict(det_silent=300), "Home-made alarms never lapse": dict(kit_lapse=1e-6),
            "Home-made alarms lapse once a year": dict(kit_lapse=1.0), "Tool is free, equal set-up": dict(tool_price=0, tool_setup=16), "No refit can be prepared in advance": dict(prep_share=0),
            "Only a third of changes announced": dict(cc_share=.33), "Models are never dropped": dict(tol=1e6), "Engineer never leaves": dict(rate_leave=0)}
    show = ["RETIRE", "0", "R", "C", "A", "AC", "RAC", "TC", "ACP", "RTCP"]
    variants = {k: {a: float(net(run(a, {**BASE, **ch}, Z)).mean()) for a in show} for k, ch in test.items()}
    print(f"base done ({time.time() - t0:.0f} s)", flush=True)
    with Pool(2) as pool: J = pool.map(joint_one, range(NJOINT), chunksize=10)
    X, VAL, COST, P5 = (np.array(a) for a in zip(*J)); ix = NAMES.index; NET = VAL * V - COST
    best = {str(v): {k: float(np.mean((VAL * v - COST).argmax(1) == a)) for a, k in enumerate(NAMES)} for v in VS}
    def d(a, b, v=V): return (VAL[:, ix(a)] - VAL[:, ix(b)]) * v - (COST[:, ix(a)] - COST[:, ix(b)])
    def rec(a, b): x = d(a, b); return dict(base=res[a]["net"] - res[b]["net"], q=q3(x), positive=float((x > 0).mean()), positive_by_v={str(v): float((d(a, b, v) > 0).mean()) for v in VS})
    pairs = {f"{a} - {b}": rec(a, b) for a, b in (("AC", "0"), ("AC", "RAC"), ("RAC", "AC"), ("AC", "A"), ("AC", "C"), ("A", "0"), ("C", "0"), ("R", "0"), ("TC", "AC"), ("ACP", "AC"), ("T", "A"), ("T", "R"), ("RTCP", "AC"), ("RETIRE", "0"), ("RETIRE", "AC"), ("RAC", "R"))}
    # effect of one block averaged over every combination of the others
    def main_effect(f, w):
        L, B = [], []
        for k, (r, a, c, p, ret) in POL.items():
            if ret: continue
            s = dict(r=r, a=a, c=c, p=p)
            if s[f] != w[1]: continue
            s[f] = w[0]; o = ("R" * s["r"] + ["", "A", "T"][s["a"]] + "C" * s["c"] + "P" * s["p"]) or "0"; L.append(d(k, o)); B.append(res[k]["net"] - res[o]["net"])
        x = np.mean(L, 0); return dict(base=float(np.mean(B)), q=q3(x), positive=float((x > 0).mean()), always=float(np.mean(np.min(L, 0) > 0)), pairs=len(L))
    blocks = {"review": main_effect("r", (0, 1)), "alarms": main_effect("a", (0, 1)), "tool": main_effect("a", (0, 2)), "tool_over_alarms": main_effect("a", (1, 2)), "change": main_effect("c", (0, 1)), "person": main_effect("p", (0, 1))}
    def drivers(x): 
        rk = lambda z: np.argsort(np.argsort(z)); r = [np.corrcoef(rk(X[:, j]), rk(x))[0, 1] for j in range(X.shape[1])]
        return [[KEYS[j], float(r[j])] for j in np.argsort(-np.abs(r))[:5]]
    dr = {k: drivers(d(*k.split(" - "))) for k in ("AC - 0", "RAC - AC", "TC - AC", "AC - A", "A - 0", "ACP - AC", "R - 0")}
    ds = X[:, KEYS.index("det_silent")]; lap = X[:, KEYS.index("kit_lapse")]; rv = d("RAC", "AC")
    bins = [[30, 60], [60, 120], [120, 200], [200, 300]]
    scatter = dict(det_silent=ds.round(1).tolist(), kit_lapse=lap.round(3).tolist(), review_gain=rv.round(0).tolist(), tool_gain=d("TC", "AC").round(0).tolist(),
                   tool_extra=(3 * (X[:, KEYS.index("tool_price")] + 12 * X[:, KEYS.index("rate_hour")] * (X[:, KEYS.index("tool_month")] - X[:, KEYS.index("kit_month")]))).round(0).tolist())
    joint = dict(draws=NJOINT, plants=NJOINT_RUN, inputs=len(IN), best=best, net={k: q3(NET[:, a]) for a, k in enumerate(NAMES)}, value={k: q3(VAL[:, a] / 3) for a, k in enumerate(NAMES)},
                 regret={k: [float((NET.max(1) - NET[:, a]).mean()), float(np.percentile(NET.max(1) - NET[:, a], 95))] for a, k in enumerate(NAMES)},
                 p05_person=float(np.mean(P5[:, ix("ACP")] > P5[:, ix("AC")])), review_by_delay=[[*b, float((rv[(ds >= b[0]) & (ds < b[1])] > 0).mean())] for b in bins],
                 has={v: {f: float(sum(s for k, s in best[v].items() if f in k and k != "RETIRE")) for f in "RATCP"} for v in best}, drivers=dr, scatter=scatter)
    json.dump(dict(version="V3", seed=SEED, runs=NRUN, value=V, inputs={k: list(v) for k, v in IN.items()}, shares=SH, results=res, max_se=se, variants=variants, pairs=pairs, blocks=blocks, joint=joint),
              open(os.path.join(HERE, "results_V3.json"), "w"), indent=1)
    print(f"wrote results_V3.json ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
