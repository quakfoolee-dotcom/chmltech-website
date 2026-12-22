"""Predictive maintenance when failures are rare: maintenance policies compared on cost (V2, Dec 14 2026).
Chmltech Online Journal, Vol. 106, Issue 42. Paper A2 of the series "AI for smart manufacturing".

Data: NASA C-MAPSS turbofan run-to-failure data (Saxena, Goebel, Simon & Eklund, 2008), subsets FD001 (one fault mode)
and FD003 (two fault modes). Each engine is treated as one machine run from service entry to failure; one cycle is one
operating period (the paper reads it as about one operating week).

Policies (each decides, at every cycle, using only data up to that cycle):
  RTF   run to failure: no maintenance until the machine fails
  FIXED fixed interval: overhaul at age T, with T chosen from the failure ages seen in training (needs failure history)
  HI-0  health indicator with a label-free alarm: distance of the smoothed sensors from the healthy commissioning data,
        alarm at the 99.5th percentile of the scores of the HEALTHY..HEALTHY+20 cycles that follow each reference machine's
        baseline (scores not used to build the baseline), held for 3 cycles in a row (needs no failures at all)
  HI    the same health indicator with its alarm level tuned on cost against recorded failures
  RUL   supervised remaining-useful-life model (gradient-boosted trees on rolling sensor features); act when the
        predicted remaining life falls to a level tuned on cost (needs failure history)
A condition alarm leads to maintenance LEAD cycles later (time to plan, order parts and schedule the stop); if the machine
fails first, the failure counts. A fixed-interval overhaul is scheduled in advance, so it has no lead time.

Cost: planned maintenance costs 1 unit; a failure costs RATIO units (base 5: downtime, damage, expediting).
Score: cost per 1,000 operating cycles over the held-out machines (renewal-reward cost rate). Lower is better.

Usage:  python3 pdm_V2.py DATA_DIR            # full run, writes results_V2.json next to this file
        python3 pdm_V2.py DATA_DIR --quick    # main comparison only
DATA_DIR holds train_FD001.txt and train_FD003.txt (and test_FD001.txt, RUL_FD001.txt for the benchmark check).
Needs numpy, pandas, scikit-learn.

Changelog
  V1 (Dec 14 2026): first issue.
  V2 (Dec 14 2026): after the red team. The label-free alarm's level is now set on scores the baseline did not use (the 20
      cycles after each reference machine's baseline), and its healthy data come from every available machine, not only the
      failed ones; paired bootstrap intervals for the savings; age-only benchmark baseline.
"""
import json, os, sys, time
import numpy as np
import pandas as pd
from sklearn.covariance import LedoitWolf
from sklearn.ensemble import HistGradientBoostingRegressor

HERE = os.path.dirname(os.path.abspath(__file__))
SENS = [2, 3, 4, 7, 8, 9, 11, 12, 13, 14, 15, 17, 20, 21]   # sensors that vary in FD001/FD003
W, HEALTHY, PERSIST, LEAD, CAP = 10, 30, 3, 5, 125
RATIO0, SEED = 5.0, 20261214
Q0S = (0.99, 0.999, 2)   # 2 = twice the 99.9th percentile
COLS = ["unit", "cycle", "op1", "op2", "op3"] + [f"s{i}" for i in range(1, 22)]


def load(path):
    d = pd.read_csv(path, sep=r"\s+", header=None, names=COLS)
    return d


def features(d):
    """Per engine: causal rolling mean (window W) and slope (window 2W) of each sensor, plus age. Dict unit -> arrays."""
    out = {}
    for u, g in d.groupby("unit"):
        x = g[[f"s{i}" for i in SENS]].to_numpy(float)
        m = pd.DataFrame(x).rolling(W, min_periods=1).mean().to_numpy()
        n = len(x); t = np.arange(n, dtype=float)
        sl = np.zeros_like(x)
        k = 2 * W
        for j in range(n):                      # least-squares slope over the last k cycles
            a = max(0, j - k + 1)
            if j - a >= 2:
                tt = t[a:j + 1] - t[a:j + 1].mean(); sl[j] = (tt @ (x[a:j + 1] - x[a:j + 1].mean(0))) / (tt @ tt)
        out[int(u)] = dict(raw=x, mean=m, slope=sl, age=t + 1, life=n)
    return out


# ---------- policies: each returns the action cycle per engine (np.inf = never) ----------
def first_cross_up(series, thr):
    """First index where the running max of `series` exceeds thr (series = persistence-filtered score)."""
    M = np.maximum.accumulate(series)
    i = np.searchsorted(M, thr, side="right")
    return i if i < len(series) else np.inf


def hi_fit(F, units):
    """Healthy spread: deviations of each machine's first HEALTHY cycles from its own baseline, pooled over machines."""
    ref = np.vstack([F[u]["mean"][:HEALTHY] - F[u]["mean"][:HEALTHY].mean(0) for u in units])
    mu = np.zeros(ref.shape[1]); sd = ref.std(0) + 1e-9
    lw = LedoitWolf().fit(ref / sd)
    return dict(mu=mu, sd=sd, P=lw.precision_)


def hi_score(F, u, h):
    """Distance of the smoothed sensors from this machine's own commissioning baseline (its first HEALTHY cycles),
    scaled by the fleet's healthy spread. No score before the baseline is complete."""
    base = F[u]["mean"][:HEALTHY].mean(0)
    z = (F[u]["mean"] - base) / h["sd"]
    s = np.sqrt(np.einsum("ij,jk,ik->i", z, h["P"], z))
    # persistence: the score must stay high for PERSIST cycles -> use the min over the last PERSIST cycles
    s[:HEALTHY] = 0.0
    return pd.Series(s).rolling(PERSIST, min_periods=PERSIST).min().fillna(0).to_numpy()


def hi_raw(F, u, h):
    base = F[u]["mean"][:HEALTHY].mean(0)
    z = (F[u]["mean"] - base) / h["sd"]
    return np.sqrt(np.einsum("ij,jk,ik->i", z, h["P"], z))


def hi_persist(s):
    return pd.Series(s).rolling(PERSIST, min_periods=PERSIST).min().fillna(0).to_numpy()


def cost_of(act, lives, ratio, lead):
    """act: alarm/planned cycle per engine (inf = none). Returns cost rate per 1000 cycles and details."""
    act = np.asarray(act, float); lives = np.asarray(lives, float)
    done = act + lead
    planned = done < lives
    cost = np.where(planned, 1.0, ratio).sum()
    cycles = np.where(planned, done, lives).sum()
    unused = np.where(planned, lives - done, 0.0)
    return dict(rate=1000 * cost / cycles, prevented=float(planned.mean()), failures=int((~planned).sum()),
                unused_mean=float(unused[planned].mean()) if planned.any() else 0.0, n=len(lives))


def tune(score_fn, grid, lives, ratio, lead):
    best = None
    for g in grid:
        r = cost_of(score_fn(g), lives, ratio, lead)["rate"]
        if best is None or r < best[1] - 1e-12: best = (g, r)
    return best[0]


def fixed_T(train_lives, ratio):
    """Age replacement: minimize [1*P(L>T) + ratio*P(L<=T)] / E[min(L,T)] over the empirical failure ages."""
    L = np.sort(np.asarray(train_lives, float))
    best = (L.max() + 1, np.inf)
    for T in np.arange(10, L.max() + 2):
        pf = (L <= T).mean()
        rate = (1 * (1 - pf) + ratio * pf) / np.minimum(L, T).mean()
        if rate < best[1]: best = (T, rate)
    return best[0]


def rul_xy(F, units):
    X, y = [], []
    for u in units:
        f = F[u]; X.append(np.hstack([f["mean"], f["slope"], f["age"][:, None]]))
        y.append(np.minimum(f["life"] - f["age"], CAP))
    return np.vstack(X), np.concatenate(y)


def rul_model(F, units, seed):
    X, y = rul_xy(F, units)
    return HistGradientBoostingRegressor(max_iter=200, learning_rate=0.08, max_leaf_nodes=15, min_samples_leaf=20,
                                         l2_regularization=1.0, random_state=seed).fit(X, y)


def rul_pred(F, u, m):
    f = F[u]
    p = m.predict(np.hstack([f["mean"], f["slope"], f["age"][:, None]]))
    return pd.Series(p).rolling(PERSIST, min_periods=1).max().to_numpy()   # act only when the last PERSIST predictions agree


def first_cross_down(p, h):
    Mn = np.minimum.accumulate(p)
    i = np.searchsorted(-Mn, -h, side="left")
    return i + 1 if i < len(p) else np.inf


def policies(F, train, test, ratio, lead, seed, with_rul=True, healthy_units=None):
    """Fit every policy on `train` engines, return the action cycle on `test` engines for each policy."""
    lives_tr = np.array([F[u]["life"] for u in train]); lives_te = np.array([F[u]["life"] for u in test])
    act = {"RTF": np.full(len(test), np.inf)}
    T = fixed_T(lives_tr, ratio); act["FIXED"] = np.full(len(test), float(T))
    # health indicator: reference from the first HEALTHY cycles of the training engines (and, in practice, of any machine)
    h = hi_fit(F, train)
    S_tr = {u: hi_score(F, u, h) for u in train}; S_te = {u: hi_score(F, u, h) for u in test}
    ref = train if healthy_units is None else healthy_units   # the label-free alarm needs healthy data only, from any machine
    healthy = np.concatenate([hi_persist(hi_raw(F, u, h))[HEALTHY:HEALTHY + 20] for u in ref])
    thr0 = float(np.quantile(healthy, 0.995))
    act["HI-0"] = np.array([first_cross_up(S_te[u], thr0) + 1 for u in test])
    for q in Q0S:   # sensitivity of the label-free alarm to the percentile chosen
        t_q = float(np.quantile(healthy, q)) if q < 1 else 2.0 * float(np.quantile(healthy, 0.999))
        act[f"HI-0 q{q}"] = np.array([first_cross_up(S_te[u], t_q) + 1 for u in test])
    allsc = np.concatenate([S_tr[u] for u in train])
    grid = np.unique(np.quantile(allsc, np.linspace(0.30, 0.999, 120)))
    thr = tune(lambda g: np.array([first_cross_up(S_tr[u], g) + 1 for u in train]), grid, lives_tr, ratio, lead)
    act["HI"] = np.array([first_cross_up(S_te[u], thr) + 1 for u in test])
    if with_rul:
        # threshold tuned on out-of-fold predictions inside the training set, so it is not tuned on fitted values
        k = min(5, len(train))
        if k >= 2:
            folds = np.array_split(np.random.default_rng(seed).permutation(train), k)
            oof = {}
            for f_ in folds:
                m_ = rul_model(F, [u for u in train if u not in set(f_)], seed)
                for u in f_: oof[u] = rul_pred(F, u, m_)
            hs = np.arange(1, 80)
            hstar = tune(lambda g: np.array([first_cross_down(oof[u], g) for u in train]), hs, lives_tr, ratio, lead)
        else:
            hstar = 30.0
        m = rul_model(F, train, seed)
        act["RUL"] = np.array([first_cross_down(rul_pred(F, u, m), hstar) for u in test])
    return act, lives_te, dict(T=float(T), hi_thr0=thr0, hi_thr=float(thr), **({"rul_h": float(hstar)} if with_rul else {}))


def lead_for(policy, lead):
    """A fixed-interval overhaul is planned in advance, so it has no lead time; a condition alarm does."""
    return 0 if policy == "FIXED" else lead


def kfold(units, k, rng):
    p = rng.permutation(units); return np.array_split(p, k)


def main_comparison(F, ratio, lead, seed, k=5, boot=False):
    units = np.array(sorted(F)); rng = np.random.default_rng(seed)
    acts = {}; lives = []; params = []
    for fold in kfold(units, k, rng):
        tr = np.array([u for u in units if u not in set(fold)])
        a, l, p = policies(F, tr, fold, ratio, lead, seed, healthy_units=tr)
        for kk, v in a.items(): acts.setdefault(kk, []).append(v)
        lives.append(l); params.append(p)
    lives = np.concatenate(lives)
    res = {kk: cost_of(np.concatenate(v), lives, ratio, lead_for(kk, lead)) for kk, v in acts.items()}
    if boot:
        res["bootstrap"] = bootstrap({kk: np.concatenate(v) for kk, v in acts.items()}, lives, ratio, lead, seed)
    return res, params


def per_engine(act, lives, ratio, lead):
    done = np.asarray(act, float) + lead; planned = done < lives
    return np.where(planned, 1.0, ratio), np.where(planned, done, lives)


def bootstrap(acts, lives, ratio, lead, seed, B=2000):
    """Paired bootstrap over machines of the saving of policy a against policy b (1 - cost rate a / cost rate b), 95% interval."""
    rng = np.random.default_rng(seed + 7); n = len(lives)
    pe = {k: per_engine(v, lives, ratio, lead_for(k, lead)) for k, v in acts.items()}
    out = {}
    for a, b in (("RUL", "FIXED"), ("HI", "FIXED"), ("RUL", "HI"), ("HI-0", "FIXED")):
        sv = []
        for _ in range(B):
            i = rng.integers(0, n, n)
            ra = pe[a][0][i].sum() / pe[a][1][i].sum(); rb = pe[b][0][i].sum() / pe[b][1][i].sum()
            sv.append(1 - ra / rb)
        out[f"{a}_vs_{b}"] = dict(lo=float(np.percentile(sv, 2.5)), hi=float(np.percentile(sv, 97.5)),
                                  point=float(1 - (pe[a][0].sum() / pe[a][1].sum()) / (pe[b][0].sum() / pe[b][1].sum())))
    return out


def data_quantity(F, ratio, lead, seed, ns=(2, 3, 5, 8, 12, 20, 40, 80), splits=4, reps=6, n_test=20):
    units = np.array(sorted(F)); rng = np.random.default_rng(seed + 1)
    res = {n: {} for n in ns}
    for s in range(splits):
        perm = rng.permutation(units); test, pool = perm[:n_test], perm[n_test:]
        for n in ns:
            for r in range(reps if n < len(pool) else 1):
                tr = rng.choice(pool, size=n, replace=False)
                a, l, _ = policies(F, tr, test, ratio, lead, seed + r, healthy_units=pool)
                for kk, v in a.items(): res[n].setdefault(kk, []).append(cost_of(v, l, ratio, lead_for(kk, lead))["rate"])
    out = {}
    for n, d in res.items():
        out[n] = {kk: dict(mean=float(np.mean(v)), p10=float(np.percentile(v, 10)), p90=float(np.percentile(v, 90)), runs=len(v))
                  for kk, v in d.items()}
        f = np.array(d["FIXED"])   # paired: same training machines and test machines in each run
        out[n]["beats_fixed"] = {kk: float(np.mean(np.array(d[kk]) < f)) for kk in ("HI", "RUL", "HI-0")}
    return out


def ratio_sweep(F, lead, seed, ratios=(2, 3, 5, 10, 20)):
    return {r: {kk: v["rate"] for kk, v in main_comparison(F, r, lead, seed)[0].items() if kk != "bootstrap"} for r in ratios}


def lead_sweep(F, ratio, seed, leads=(0, 5, 10, 20, 30)):
    return {L: {kk: v["rate"] for kk, v in main_comparison(F, ratio, L, seed)[0].items() if kk != "bootstrap"} for L in leads}


def benchmark(dd, seed):
    """Sanity check of the RUL model on the official FD001 test set (RMSE of the last-cycle prediction, target capped at 125)."""
    tr = features(load(os.path.join(dd, "train_FD001.txt"))); te = features(load(os.path.join(dd, "test_FD001.txt")))
    rul = np.loadtxt(os.path.join(dd, "RUL_FD001.txt"))
    m = rul_model(tr, sorted(tr), seed)
    pred = np.array([m.predict(np.hstack([te[u]["mean"], te[u]["slope"], te[u]["age"][:, None]]))[-1] for u in sorted(te)])
    true = np.minimum(rul, CAP)
    ytr = np.concatenate([np.minimum(tr[u]["life"] - tr[u]["age"], CAP) for u in sorted(tr)])
    const = float(np.sqrt(np.mean((ytr.mean() - true) ** 2)))   # baseline: always predict the training mean
    Xa = np.concatenate([tr[u]["age"] for u in sorted(tr)])[:, None]
    ma = HistGradientBoostingRegressor(max_iter=200, random_state=seed).fit(Xa, ytr)
    pa = np.array([ma.predict(np.array([[te[u]["age"][-1]]]))[0] for u in sorted(te)])
    age_only = float(np.sqrt(np.mean((pa - true) ** 2)))           # baseline: remaining life from age alone
    return dict(rmse=float(np.sqrt(np.mean((pred - true) ** 2))), mae=float(np.mean(np.abs(pred - true))), engines=len(true),
                rmse_constant_baseline=const, rmse_age_only_baseline=age_only)


def main(argv):
    dd = argv[0] if argv and not argv[0].startswith("--") else HERE
    quick = "--quick" in argv
    t0 = time.time(); out = dict(version="V2", seed=SEED, window=W, healthy_cycles=HEALTHY, persistence=PERSIST,
                                 lead_cycles=LEAD, rul_cap=CAP, base_ratio=RATIO0, sensors=SENS)
    for ds in ("FD001", "FD003"):
        F = features(load(os.path.join(dd, f"train_{ds}.txt")))
        lives = np.array([F[u]["life"] for u in sorted(F)])
        r, p = main_comparison(F, RATIO0, LEAD, SEED, boot=True)
        out[ds] = dict(engines=len(F), life=dict(min=int(lives.min()), median=float(np.median(lives)), mean=float(lives.mean()),
                                                 max=int(lives.max()), cv=float(lives.std() / lives.mean())),
                       main=r, params=p)
        print(f"\n{ds}: {len(F)} engines, life {lives.min()}-{lives.max()} cycles (median {np.median(lives):.0f})")
        for kk, v in r.items():
            if kk == "bootstrap": print("  bootstrap", {a: (round(b["lo"], 3), round(b["hi"], 3)) for a, b in v.items()}); continue
            print(f"  {kk:6s} cost/1000 cycles {v['rate']:6.2f}  failures prevented {100 * v['prevented']:5.1f}%  unused life {v['unused_mean']:5.1f}")
        if not quick:
            out[ds]["ratio_sweep"] = ratio_sweep(F, LEAD, SEED)
            out[ds]["lead_sweep"] = lead_sweep(F, RATIO0, SEED)
            if ds == "FD001":
                out[ds]["data_quantity"] = data_quantity(F, RATIO0, LEAD, SEED)
                for n, d in out[ds]["data_quantity"].items():
                    print(f"  n={n:3d} " + "  ".join(f"{k} {v['mean']:.2f}" for k, v in d.items() if "mean" in v))
            print(f"  ({time.time() - t0:.0f} s)")
    if not quick:
        out["benchmark_FD001"] = benchmark(dd, SEED); print("benchmark", out["benchmark_FD001"])
        json.dump(out, open(os.path.join(HERE, "results_V2.json"), "w"), indent=1, default=float)
        print("wrote results_V2.json")


if __name__ == "__main__":
    main(sys.argv[1:])
