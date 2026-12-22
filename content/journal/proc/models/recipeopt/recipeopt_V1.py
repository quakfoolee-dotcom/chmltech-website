"""Bayesian optimization versus design of experiments for recipe and setpoint tuning
(Chmltech Online Journal, Vol. 106, Issue 45; paper A5). V1, Dec 19 2026.

Question: a plant wants a better recipe for an exothermic batch reaction. How many trial batches does each way of searching
need to get close to the best recipe, and how many unsafe batches does it run on the way?

Plant: a 1 m3 batch reactor, A -> B -> C (B is the product), Arrhenius kinetics with the second step more sensitive to
temperature, exothermic, with limited jacket cooling. The control system holds the temperature setpoint while the cooling
can remove the heat of reaction; when it cannot, the temperature runs away. A batch is unsafe if the temperature exceeds the
setpoint by more than 10 K. Each simulated "plant" has its own rate constants (lognormal, 15%), unknown to the methods, and
every batch has random variation (rates 3%) and an analysis error (B, 1.5%).
Recipe: temperature setpoint T (330-375 K), catalyst loading (0.5-3, relative), initial A (1-4 kmol/m3), batch time (1-6 h).
Goal: profit per reactor hour = (100 B - 30 A0 - 20 cat) / (batch time + 1 h turnaround), $ per h per m3.
An unsafe batch earns nothing and costs a penalty (lost batch, clean-up, investigation): -1,000 $ for the batch.

Methods
  OFAT    one factor at a time from the current recipe, five levels per factor, keep the best, cycle the factors
  DOE     fractional factorial 2^(4-1) + centre (9 runs, linear model) or face-centred central composite (27 runs,
          quadratic response surface), then confirmation batches at the predicted best (safety from a fitted model of the
          temperature excursion); DOE-box is the central composite design in a cautious box around the current recipe
          (+/- 20% of each range), as an engineer wary of runaway would plan it
  RANDOM  Latin hypercube, keep the best safe batch
  BO      Gaussian-process Bayesian optimization, expected improvement, 5 starting batches (an unsafe batch enters the
          model at the lowest safe profit seen)
  BO-S    the same with a second Gaussian process for the temperature excursion; expected improvement times the probability
          of a safe batch, candidates only where that probability is at least 0.9
Scoring (summarized by the median over plants, because a recipe recommended too close to the runaway limit has a large
negative expected profit that would dominate a mean; the share of plants whose recommended recipe would run away in more
than 0.5% of batches is reported alongside): the true expected profit (over batch-to-batch variation, unsafe batches at the penalty) of the recipe each method would
recommend after n batches, as a share of the gap between the current recipe and the best recipe by the same measure (0 = no
better than today, 1 = the best; the best is the better of an extensive search of the noise-free plant and every recipe any
method tried). A method recommends only among its trial batches that stayed within half the excursion
limit (5 K): OFAT, random search and DOE the best measured such batch, BO the best by its model. Also counted: the unsafe
batches each method runs.

Usage: python3 recipeopt_V1.py [--quick]     writes results_V1.json
Changelog
  V1 (Dec 19 2026): first issue.
"""
import json, os, sys, time, warnings
import numpy as np
from scipy.stats import norm, qmc
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import Matern, WhiteKernel, ConstantKernel
from sklearn.exceptions import ConvergenceWarning
warnings.filterwarnings("ignore", category=ConvergenceWarning)

HERE = os.path.dirname(os.path.abspath(__file__))
QUICK = "--quick" in sys.argv
SEED = 20261219
LO = np.array([330.0, 0.5, 1.0, 1.0]); HI = np.array([375.0, 3.0, 4.0, 6.0])
NAMES = ["Temperature setpoint (K)", "Catalyst loading", "Initial A (kmol/m3)", "Batch time (h)"]
CURRENT = np.array([345.0, 1.2, 2.5, 2.5])        # the plant's current recipe
BUDGET = 40
NPLANTS = 8 if QUICK else 40
SAFE_DT = 10.0                                    # K above setpoint
PENALTY = -1000.0                                 # $ for an unsafe batch (whole batch)
MARGIN = SAFE_DT / 2                              # a recipe is only adopted if it stays within half the excursion limit
R = 8.314e-3                                      # kJ/mol/K
K1, K2, E1, E2 = 0.5, 0.06, 60.0, 110.0           # 1/h at 350 K and cat = 1; kJ/mol
DH1, DH2 = -1.0e5, -0.6e5                         # kJ/kmol
MCP, UA, TC = 3500.0, 4200.0, 300.0               # kJ/K, kJ/h/K, coolant K
VB, CA, CC, TURN = 100.0, 30.0, 20.0, 1.0


def simulate(X, plant, noise_rng=None, dt=1.0 / 120, eps=None):
    """Simulate batches for recipes X (n x 4) on a plant (rate multipliers m1, m2). Returns profit per hour, final B,
    and the maximum temperature excursion above setpoint (K). noise_rng adds batch-to-batch variation."""
    X = np.atleast_2d(X); n = len(X)
    Tset, cat, A0, tb = X.T
    m1 = np.full(n, plant[0]); m2 = np.full(n, plant[1])
    if eps is not None:                               # given batch-to-batch variation (n x 2 standard normals)
        m1 = m1 * np.exp(0.03 * eps[:, 0]); m2 = m2 * np.exp(0.03 * eps[:, 1])
    elif noise_rng is not None:
        m1 = m1 * np.exp(noise_rng.normal(0, 0.03, n)); m2 = m2 * np.exp(noise_rng.normal(0, 0.03, n))
    A = A0.copy(); B = np.zeros(n); T = Tset.copy(); dTmax = np.zeros(n)
    steps = int(np.ceil(HI[3] / dt))
    for s in range(steps):
        act = (s * dt) < tb
        if not act.any(): break
        k1 = cat * K1 * m1 * np.exp(-E1 / R * (1 / T - 1 / 350.0)); k2 = cat * K2 * m2 * np.exp(-E2 / R * (1 / T - 1 / 350.0))
        r1 = k1 * A; r2 = k2 * B
        q = -DH1 * r1 - DH2 * r2                        # kJ/h released
        qmax = UA * (T - TC)                            # most the jacket can remove
        dT = np.where((T <= Tset + 1e-9) & (q <= qmax), 0.0, (q - qmax) / MCP)
        A = np.where(act, A - r1 * dt, A); B = np.where(act, B + (r1 - r2) * dt, B)
        T = np.where(act, np.maximum(Tset, T + dT * dt), T)
        dTmax = np.maximum(dTmax, T - Tset)
        A = np.maximum(A, 0); B = np.maximum(B, 0)
    profit = (VB * B - CA * A0 - CC * cat) / (tb + TURN)
    return profit, B, dTmax


def run_batch(x, plant, rng):
    """One trial batch: measured profit (with analysis error), measured excursion, true safety."""
    p, B, dT = simulate(x, plant, rng)
    Bm = B * (1 + rng.normal(0, 0.015, len(B)))
    pm = (VB * Bm - CA * x[:, 2] - CC * x[:, 1]) / (x[:, 3] + TURN)
    unsafe = dT > SAFE_DT
    pm = np.where(unsafe, PENALTY / (x[:, 3] + TURN), pm)
    return pm, dT + rng.normal(0, 0.3, len(dT)), unsafe


def true_value(x, plant, draws=128):
    """Expected profit per hour of a recipe over batch-to-batch variation (an unsafe batch counts at the penalty), and the
    share of its batches that would be unsafe. Common random numbers, so recipes are compared on the same draws."""
    x = np.atleast_2d(x); n = len(x)
    E = np.random.default_rng(7).normal(0, 1, (draws, 2))      # the same draws for every recipe, whatever the call
    X = np.repeat(x, draws, 0); p, _, dT = simulate(X, plant, eps=np.tile(E, (n, 1)))
    v = np.where(dT > SAFE_DT, PENALTY / (X[:, 3] + TURN), p).reshape(n, draws)
    return v.mean(1), (dT > SAFE_DT).reshape(n, draws).mean(1)


def optimum(plant, rng):
    """Best recipe: highest expected profit over batch-to-batch variation, with unsafe batches at the penalty, so that a
    recipe too close to the runaway limit loses value. Dense random search, then local refinement."""
    def score(C, draws=64):
        return true_value(C, plant, draws=draws)[0]
    U = qmc.LatinHypercube(d=4, seed=rng).random(3000); X = LO + U * (HI - LO)
    v = score(X, 16); starts = X[np.argsort(v)[-8:]]; found = []
    for best in starts:                                   # refine from the eight best starting points
        bv = score(best[None])[0]; step = (HI - LO) * 0.05
        for it in range(8):
            C = np.r_[best[None], np.clip(best + rng.normal(0, 1, (150, 4)) * step, LO, HI)]
            cv = score(C)
            if cv.max() >= bv: bv, best = cv.max(), C[np.argmax(cv)]
            step *= 0.6
        found.append(best)
    found = np.array(found); fv = true_value(found, plant, draws=256)[0]
    return found[np.argmax(fv)], float(fv.max())


def to_u(X): return (X - LO) / (HI - LO)
def from_u(U): return LO + np.asarray(U) * (HI - LO)


# ---------------------------------------------------------------- methods: each returns the list of batches run (X, pm, dTm, unsafe)
def m_random(plant, rng, budget=BUDGET):
    X = from_u(qmc.LatinHypercube(d=4, seed=rng).random(budget))
    pm, dTm, un = run_batch(X, plant, rng); return X, pm, dTm, un


def m_ofat(plant, rng, budget=BUDGET):
    xs, ps, ds, us = [], [], [], []
    cur = CURRENT.copy(); pm, dTm, un = run_batch(cur[None], plant, rng)
    xs.append(cur.copy()); ps.append(pm[0]); ds.append(dTm[0]); us.append(un[0]); best_p = pm[0]
    f = 0; width = 0.5
    while len(xs) < budget:
        lv = np.clip(cur[f] + np.array([-1, -0.5, 0.5, 1]) * width * (HI[f] - LO[f]) / 2, LO[f], HI[f])
        cand = np.repeat(cur[None], 4, 0); cand[:, f] = lv
        cand = cand[:budget - len(xs)]
        pm, dTm, un = run_batch(cand, plant, rng)
        for c, p_, d_, u_ in zip(cand, pm, dTm, un):
            xs.append(c); ps.append(p_); ds.append(d_); us.append(u_)
        safe_p = np.where(un, -np.inf, pm)
        if safe_p.max() > best_p: best_p = safe_p.max(); cur = cand[np.argmax(safe_p)].copy()
        f = (f + 1) % 4
        if f == 0: width *= 0.6
    return np.array(xs), np.array(ps), np.array(ds), np.array(us)


def quad_features(U, quadratic=True):
    Z = 2 * U - 1; cols = [np.ones(len(Z))] + [Z[:, i] for i in range(4)]
    if quadratic:
        cols += [Z[:, i] * Z[:, j] for i in range(4) for j in range(i, 4)]
    return np.column_stack(cols)


def m_doe(plant, rng, design="ccd", n_confirm=3, box=None):
    if design == "frac":
        base = np.array([[a, b, c, a * b * c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], float)
        D = np.r_[base, np.zeros((1, 4))]
    else:
        fac = np.array([[a, b, c, d] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1) for d in (-1, 1)], float)
        ax = np.r_[np.eye(4), -np.eye(4)]; D = np.r_[fac, ax, np.zeros((3, 4))]
    if box is None: lo_u, hi_u = np.zeros(4), np.ones(4)
    else: lo_u, hi_u = np.clip(to_u(CURRENT) - box, 0, 1), np.clip(to_u(CURRENT) + box, 0, 1)
    U = lo_u + (D + 1) / 2 * (hi_u - lo_u); X = from_u(U)
    pm, dTm, un = run_batch(X, plant, rng)
    U = (D + 1) / 2                                   # fit in coded units of the design box
    quad = design == "ccd"
    Phi = quad_features(U, quad)
    ok = ~un
    # profit surface fitted on safe batches; excursion surface on all (log scale)
    wp, *_ = np.linalg.lstsq(Phi[ok], pm[ok], rcond=None)
    wd, *_ = np.linalg.lstsq(Phi, np.log1p(np.maximum(dTm, 0)), rcond=None)
    C = qmc.LatinHypercube(d=4, seed=rng).random(20000); Pc = quad_features(C, quad)
    pred = Pc @ wp; safe_pred = np.expm1(Pc @ wd) < SAFE_DT * 0.5
    pred = np.where(safe_pred, pred, -np.inf)
    xb = from_u(lo_u + C[np.argmax(pred)] * (hi_u - lo_u))[None].repeat(n_confirm, 0)
    p2, d2, u2 = run_batch(xb, plant, rng)
    return np.r_[X, xb], np.r_[pm, p2], np.r_[dTm, d2], np.r_[un, u2]


def gp():
    k = ConstantKernel(1.0, (1e-2, 1e2)) * Matern(length_scale=[0.3] * 4, length_scale_bounds=(0.03, 5.0), nu=2.5) + WhiteKernel(1e-2, (1e-5, 1.0))
    return GaussianProcessRegressor(k, normalize_y=True, n_restarts_optimizer=1, random_state=0)


def m_bo(plant, rng, safe=False, budget=BUDGET, n0=5, ncand=3000):
    U = qmc.LatinHypercube(d=4, seed=rng).random(n0)
    if safe:   # start from a cautious box around the current recipe, as an engineer would
        U = np.clip(to_u(CURRENT) + (U - 0.5) * 0.3, 0, 1)
    X = from_u(U); pm, dTm, un = run_batch(X, plant, rng)
    while len(X) < budget:
        Ux = to_u(X)
        # an unsafe batch is entered at the lowest safe profit seen, so one penalty does not distort the whole surface
        floor = np.min(pm[~un]) if (~un).any() else 0.0
        g = gp().fit(Ux, np.where(un, floor, pm))
        C = rng.random((ncand, 4))
        # local candidates around the best safe batches too
        bs = Ux[np.argsort(np.where(un, -np.inf, pm))[-3:]]
        C = np.r_[C, np.clip(bs[rng.integers(0, len(bs), 1000)] + rng.normal(0, 0.05, (1000, 4)), 0, 1)]
        mu, sd = g.predict(C, return_std=True); sd = np.maximum(sd, 1e-9)
        fbest = np.max(np.where(un, -np.inf, pm)) if (~un).any() else pm.max()
        z = (mu - fbest) / sd; ei = (mu - fbest) * norm.cdf(z) + sd * norm.pdf(z)
        if safe:
            gs = gp().fit(Ux, np.log1p(np.maximum(dTm, 0)))
            ms, ss = gs.predict(C, return_std=True)
            pf = norm.cdf((np.log1p(SAFE_DT) - ms) / np.maximum(ss, 1e-9))
            ei = np.where(pf >= 0.9, ei * pf, -1.0)
        x = from_u(C[np.argmax(ei)])[None]
        p1, d1, u1 = run_batch(x, plant, rng)
        X = np.r_[X, x]; pm = np.r_[pm, p1]; dTm = np.r_[dTm, d1]; un = np.r_[un, u1]
    return X, pm, dTm, un


def recommend_curve(X, pm, un, dTm, plant, budget=BUDGET, model=False):
    """True value of the recommended recipe after each batch: among trial batches that stayed within the margin, the one
    with the best measured profit, or, for the model-based methods, the best by the Gaussian-process mean (which averages
    out lucky batches)."""
    out = []; risk = []; cache = {}
    for n in range(1, budget + 1):
        if n > len(X): out.append(out[-1]); risk.append(risk[-1]); continue
        ok = (~un[:n]) & (dTm[:n] <= MARGIN)
        if not ok.any(): out.append(np.nan); risk.append(np.nan); continue
        score = pm[:n]
        if model and n >= 5:
            floor = np.min(pm[:n][~un[:n]]) if (~un[:n]).any() else 0.0
            score = gp().fit(to_u(X[:n]), np.where(un[:n], floor, pm[:n])).predict(to_u(X[:n]))
        i = int(np.argmax(np.where(ok, score, -np.inf)))
        if i not in cache:
            v_, pu_ = true_value(X[i:i + 1], plant, draws=256); cache[i] = (float(v_[0]), float(pu_[0]))
        out.append(cache[i][0]); risk.append(cache[i][1])
    return out, risk


def main():
    t0 = time.time(); rng = np.random.default_rng(SEED)
    res = {k: {"curve": [], "unsafe": [], "unsafe_cum": [], "risk": []} for k in ("OFAT", "RANDOM", "BO", "BO-S", "DOE-frac", "DOE-ccd", "DOE-box")}
    opt_vals, cur_vals, plants, xopts = [], [], [], []
    for pi in range(NPLANTS):
        plant = np.exp(rng.normal(0, 0.15, 2)); plants.append(plant.tolist())
        xo, vo = optimum(plant, rng); opt_vals.append(vo); xopts.append(xo.tolist())
        cv = float(true_value(CURRENT[None], plant)[0][0]); cur_vals.append(cv)
        runs = {}
        for name, fn in (("OFAT", m_ofat), ("RANDOM", m_random), ("BO", lambda p, r: m_bo(p, r, False)), ("BO-S", lambda p, r: m_bo(p, r, True)),
                         ("DOE-frac", lambda p, r: m_doe(p, r, "frac")), ("DOE-ccd", lambda p, r: m_doe(p, r, "ccd")),
                         ("DOE-box", lambda p, r: m_doe(p, r, "ccd", box=0.2))):
            runs[name] = fn(plant, np.random.default_rng(rng.integers(1e9)))
        # the reference best recipe: the search above, or any recipe a method tried, whichever has the higher expected profit
        allX = np.unique(np.concatenate([r_[0] for r_ in runs.values()]), axis=0); av = true_value(allX, plant, draws=256)[0]
        if av.max() > vo: vo = float(av.max()); xo = allX[np.argmax(av)]
        opt_vals[-1] = vo; xopts[-1] = np.asarray(xo).tolist()
        for name, (X, pm, dTm, un) in runs.items():
            curve, risk = recommend_curve(X, pm, un, dTm, plant, budget=len(X) if name.startswith("DOE") else BUDGET, model=name.startswith("BO"))
            res[name]["curve"].append([None if (c is None or np.isnan(c)) else (c - cv) / (vo - cv) for c in curve])
            res[name]["unsafe"].append(int(un.sum())); res[name]["unsafe_cum"].append(np.cumsum(un).tolist())
            res[name]["risk"].append(risk)
            if pi == 0: res[name]["example_X"] = X.tolist(); res[name]["example_unsafe"] = un.tolist()
        print(f"plant {pi + 1}/{NPLANTS}: optimum {vo:.0f} $/h at {np.round(xo, 2)}, current {cv:.0f}; "
              + " ".join(f"{k} {res[k]['curve'][-1][-1]:.2f}/{res[k]['unsafe'][-1]}" for k in res) + f" ({time.time() - t0:.0f} s)", flush=True)
    out = dict(version="V1", seed=SEED, budget=BUDGET, plants=NPLANTS, bounds=[LO.tolist(), HI.tolist()], names=NAMES, current=CURRENT.tolist(),
               safe_dt=SAFE_DT, penalty=PENALTY, optimum=opt_vals, current_value=cur_vals, x_opt=xopts, plant_mult=plants, methods={})
    for k, v in res.items():
        L = max(len(c) for c in v["curve"])
        arr = np.array([[np.nan if c is None else c for c in cc] + [np.nan] * (L - len(cc)) for cc in v["curve"]], float)
        rk = np.array([r_ + [r_[-1]] * (L - len(r_)) for r_ in v["risk"]], float)
        out["methods"][k] = dict(n=L, mean=np.nanmean(arr, 0).round(4).tolist(), median=np.nanmedian(arr, 0).round(4).tolist(),
                                 each_end=arr[:, -1].round(4).tolist(), risky_share=np.mean(rk > 0.005, 0).round(3).tolist(),
                                 risk_mean=np.nanmean(rk, 0).round(4).tolist(), p25=np.nanpercentile(arr, 25, 0).round(4).tolist(),
                                 p75=np.nanpercentile(arr, 75, 0).round(4).tolist(), p10=np.nanpercentile(arr, 10, 0).round(4).tolist(),
                                 p90=np.nanpercentile(arr, 90, 0).round(4).tolist(), share_none=np.mean(np.isnan(arr), 0).round(3).tolist(),
                                 unsafe_mean=float(np.mean(v["unsafe"])), unsafe_each=v["unsafe"],
                                 unsafe_cum_mean=np.mean([u + [u[-1]] * (L - len(u)) for u in v["unsafe_cum"]], 0).round(3).tolist(),
                                 example_X=v.get("example_X"), example_unsafe=v.get("example_unsafe"))
    json.dump(out, open(os.path.join(HERE, "results_V1.json"), "w"), indent=1)
    print(f"wrote results_V1.json ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
