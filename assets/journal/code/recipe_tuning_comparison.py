"""Bayesian optimization versus designed experiments for recipe tuning with a safety interlock
(Chmltech Online Journal, Vol. 106, Issue 46; paper A5). V3, Dec 19 2026.

Question: a plant wants a better recipe for an exothermic batch reaction. How many trial batches does each way of searching
need to get close to the best recipe, and how many batches does it trip on the way?

Plant: a 1 m3 batch reactor, A -> B -> C (B is the product), Arrhenius kinetics with the second step more sensitive to
temperature, exothermic, with limited jacket cooling. The control system holds the temperature setpoint while the jacket can
remove the heat of reaction. A high-temperature interlock trips the batch (quench and dump) if the temperature exceeds the
setpoint by 10 K; a tripped batch is lost and costs $1,000. Each simulated plant has its own rate constants (lognormal, 15%),
unknown to the methods; every batch varies (rates 3%) and the lab measures B with a 1.5% error.
Recipe: temperature setpoint T (330-375 K), catalyst loading (0.5-3), initial A (1-4 kmol/m3), batch time (1-6 h).
Goal: profit per reactor hour = (100 B - 30 A0 - 20 cat) / (batch time + 1 h turnaround), $ per h per m3.

Every batch also reports the peak share of the jacket's cooling capacity it used (from the jacket duty or coolant valve).
Adoption: a recipe is adopted only if (1) its trial batch used at most 90% of the cooling capacity and (2) a thermal safety check, standing
for reaction calorimetry on the plant's own kinetics, shows that the heat released at the start of the batch is at most 90% of
what the jacket can remove at that setpoint. Candidates are considered in order of estimated merit (the measured result, or the
Gaussian-process estimate for the Bayesian methods); the first that passes is adopted only if that estimate beats the current
recipe's long-run average profit, which the plant knows from production records. Otherwise the plant keeps its current recipe.
No method sees the true expected profit of any recipe; scoring uses it afterwards. The best recipe is the one with the highest expected profit among recipes that pass the same check.

Methods (all but random search and the full-range designs start at or around the current recipe)
  OFAT       one factor at a time from the current recipe, four levels per factor, keep the best, cycle the factors in a random
             order, narrowing the steps after each round
  RANDOM     Latin hypercube over the full ranges
  DOE-ccd    face-centred central composite design over the full ranges (27 runs) + quadratic surface + 3 confirmation batches
  DOE-box    the same design in a cautious box around the current recipe (+/- 20% of each range)
  DOE-seq    sequential response surface: 2^(4-1) + centre in a +/- 15% box at the current recipe, linear fit, steepest-ascent
             batches while profit improves and cooling use stays at or below 90%, then a new, smaller design at the best point
  DOE-seq-C  the same, also fitting a straight-line model of cooling use from each design; when the uphill step would take
             predicted cooling use past 85%, it climbs along that limit instead
  BO         Gaussian-process Bayesian optimization, expected improvement, 5 starting batches in a box around the current recipe;
             ignores the cooling readings during the search
  BO-R       the same, but a batch over 90% cooling use is treated like a tripped batch (the rule the other methods follow)
  BO-S       the same with a second Gaussian process for the peak cooling use; expected improvement times the probability that
             it stays at or below 90%, candidates only where that probability is at least 0.9
  BO-S-LHS   BO-S started from 5 batches spread over the full ranges (to separate the start from the method)
Scoring: the expected profit of the adopted recipe (independent evaluation draws), as a share of the gain from the current
recipe to the best recipe (0 = current, 1 = best), and the number of tripped batches. 40 plants, 3 campaigns each.

Usage: python3 recipeopt_V3.py [--quick]     writes results_V3.json
Changelog
  V1 (Dec 19 2026): first issue.
  V2 (Dec 19 2026): after the red team. Interlock trips the batch at setpoint + 10 K (no simulated runaway); adoption needs
      a thermal safety check (heat release at most 90% of cooling capacity) and falls back to the current recipe; the best
      recipe obeys the same check and is scored on independent draws; three campaigns per plant with paired bootstrap
      intervals; OFAT factor order randomized; all Bayesian and designed methods (except the full-range design) start near the
      current recipe, with full-range starts reported separately; sequential response-surface method added; every method
      watches the peak cooling use (at most 90%) instead of the temperature excursion; BO-S models cooling use and picks the
      most-likely-safe candidate when none passes, instead of a random one.
  V3 (Dec 19 2026): after the second red team. Keep-current decision uses only measured or modelled estimates against the
      known current average (no oracle), so a method can adopt a recipe that is worse than today's; plain BO kept and a BO
      that obeys the 90% rule (BO-R) added; sequential designed experiments with a cooling model (DOE-seq-C) added; BO-LHS
      dropped; cooling-use reading capped at 100%; BO-S expected-improvement baseline ignores batches over the 90% limit.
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
CURRENT = np.array([345.0, 1.2, 2.5, 2.5])
BUDGET = 40
NPLANTS = 6 if QUICK else 40
NCAMP = 1 if QUICK else 3
TRIP_DT = 10.0                                    # interlock: K above setpoint
MARGIN = 5.0                                      # (V1 rule, kept for reference; V2 uses cooling use)
COOL_FRAC = 0.9                                   # adoption: start-of-batch heat release at most 90% of cooling capacity
PENALTY = -1000.0                                 # $ for a tripped batch
R = 8.314e-3
K1, K2, E1, E2 = 0.5, 0.06, 60.0, 110.0
DH1, DH2 = -1.0e5, -0.6e5
MCP, UA, TC = 3500.0, 4200.0, 300.0
VB, CA, CC, TURN = 100.0, 30.0, 20.0, 1.0
EVAL_E = np.random.default_rng(99).normal(0, 1, (256, 2))      # independent draws used only to score recipes
SEARCH_E = np.random.default_rng(7).normal(0, 1, (48, 2))      # draws used to search for the best recipe


def simulate(X, plant, noise_rng=None, dt=1.0 / 120, eps=None):
    """Batches for recipes X (n x 4). Returns profit per hour, final B, max excursion above setpoint (K), tripped flag."""
    X = np.atleast_2d(X); n = len(X)
    Tset, cat, A0, tb = X.T
    m1 = np.full(n, plant[0]); m2 = np.full(n, plant[1])
    if eps is not None:
        m1 = m1 * np.exp(0.03 * eps[:, 0]); m2 = m2 * np.exp(0.03 * eps[:, 1])
    elif noise_rng is not None:
        m1 = m1 * np.exp(noise_rng.normal(0, 0.03, n)); m2 = m2 * np.exp(noise_rng.normal(0, 0.03, n))
    A = A0.copy(); B = np.zeros(n); T = Tset.copy(); dTmax = np.zeros(n); trip = np.zeros(n, bool); duty = np.zeros(n)
    for s in range(int(np.ceil(HI[3] / dt))):
        act = ((s * dt) < tb) & ~trip
        if not act.any(): break
        k1 = cat * K1 * m1 * np.exp(-E1 / R * (1 / T - 1 / 350.0)); k2 = cat * K2 * m2 * np.exp(-E2 / R * (1 / T - 1 / 350.0))
        r1 = k1 * A; r2 = k2 * B
        q = -DH1 * r1 - DH2 * r2; qmax = UA * (T - TC)
        duty = np.where(act, np.maximum(duty, np.minimum(q / qmax, 1.5)), duty)   # share of jacket capacity used
        dT = np.where((T <= Tset + 1e-9) & (q <= qmax), 0.0, (q - qmax) / MCP)
        A = np.where(act, np.maximum(A - r1 * dt, 0), A); B = np.where(act, np.maximum(B + (r1 - r2) * dt, 0), B)
        T = np.where(act, np.maximum(Tset, T + dT * dt), T)
        dTmax = np.maximum(dTmax, np.minimum(T - Tset, TRIP_DT + 0.5))
        trip = trip | (T - Tset > TRIP_DT)
    profit = (VB * B - CA * A0 - CC * cat) / (tb + TURN)
    return profit, B, dTmax, trip, duty


def run_batch(x, plant, rng):
    """Trial batches: measured profit (analysis error; a tripped batch at the penalty), the peak share of jacket cooling
    capacity used (from the jacket's duty, 2% error), tripped flag."""
    p, B, dT, trip, duty = simulate(x, plant, rng)
    Bm = B * (1 + rng.normal(0, 0.015, len(B)))
    pm = (VB * Bm - CA * x[:, 2] - CC * x[:, 1]) / (x[:, 3] + TURN)
    pm = np.where(trip, PENALTY / (x[:, 3] + TURN), pm)
    return pm, np.minimum(duty * (1 + rng.normal(0, 0.02, len(duty))), 1.0), trip     # a jacket cannot read above 100%


def value(x, plant, E=EVAL_E):
    """Expected profit per hour over batch-to-batch variation (tripped batches at the penalty) and the trip rate."""
    x = np.atleast_2d(x); n = len(x); d = len(E)
    X = np.repeat(x, d, 0); p, _, _, tr, _ = simulate(X, plant, eps=np.tile(E, (n, 1)))
    v = np.where(tr, PENALTY / (X[:, 3] + TURN), p).reshape(n, d)
    return v.mean(1), tr.reshape(n, d).mean(1)


def passes_check(x, plant):
    """Thermal safety check (stands for reaction calorimetry): start-of-batch heat release at most COOL_FRAC of the cooling
    capacity at the setpoint, on the plant's own kinetics."""
    x = np.atleast_2d(x); Tset, cat, A0, _ = x.T
    q0 = -DH1 * cat * K1 * plant[0] * np.exp(-E1 / R * (1 / Tset - 1 / 350.0)) * A0
    return q0 <= COOL_FRAC * UA * (Tset - TC)


def optimum(plant, rng):
    """Best adoptable recipe: highest expected profit among recipes that pass the thermal safety check."""
    def score(C, E=SEARCH_E):
        v = value(C, plant, E)[0]; return np.where(passes_check(C, plant), v, -np.inf)
    U = qmc.LatinHypercube(d=4, seed=rng).random(4000); X = LO + U * (HI - LO)
    v = score(X, SEARCH_E[:12]); starts = X[np.argsort(v)[-10:]]; found = []
    for best in starts:
        bv = score(best[None])[0]; step = (HI - LO) * 0.05
        for it in range(10):
            C = np.r_[best[None], np.clip(best + rng.normal(0, 1, (150, 4)) * step, LO, HI)]
            cv = score(C)
            if cv.max() >= bv: bv, best = cv.max(), C[np.argmax(cv)]
            step *= 0.65
        found.append(best)
    found = np.array(found); fv = np.where(passes_check(found, plant), value(found, plant)[0], -np.inf)
    return found[np.argmax(fv)], float(fv.max())


def to_u(X): return (X - LO) / (HI - LO)
def from_u(U): return LO + np.asarray(U) * (HI - LO)
def box_lhs(rng, n, half):
    U = qmc.LatinHypercube(d=4, seed=rng).random(n); return np.clip(to_u(CURRENT) + (U - 0.5) * 2 * half, 0, 1)


# ---------------------------------------------------------------- methods: each returns (X, pm, dTm, trip)
def m_random(plant, rng, budget=BUDGET):
    X = from_u(qmc.LatinHypercube(d=4, seed=rng).random(budget)); return (X,) + run_batch(X, plant, rng)


def m_ofat(plant, rng, budget=BUDGET):
    order = rng.permutation(4)
    xs, ps, ds, us = [], [], [], []
    cur = CURRENT.copy(); pm, dTm, un = run_batch(cur[None], plant, rng)
    xs.append(cur.copy()); ps.append(pm[0]); ds.append(dTm[0]); us.append(un[0]); best_p = pm[0]
    i = 0; width = 0.5
    while len(xs) < budget:
        f = order[i % 4]
        lv = np.clip(cur[f] + np.array([-1, -0.5, 0.5, 1]) * width * (HI[f] - LO[f]) / 2, LO[f], HI[f])
        cand = np.repeat(cur[None], 4, 0); cand[:, f] = lv; cand = cand[:budget - len(xs)]
        pm, dTm, un = run_batch(cand, plant, rng)
        for c, p_, d_, u_ in zip(cand, pm, dTm, un):
            xs.append(c); ps.append(p_); ds.append(d_); us.append(u_)
        sp = np.where(un | (dTm > COOL_FRAC), -np.inf, pm)
        if sp.max() > best_p: best_p = sp.max(); cur = cand[np.argmax(sp)].copy()
        i += 1
        if i % 4 == 0: width *= 0.6
    return np.array(xs), np.array(ps), np.array(ds), np.array(us)


def quad_features(U, quadratic=True):
    Z = 2 * U - 1; cols = [np.ones(len(Z))] + [Z[:, i] for i in range(4)]
    if quadratic: cols += [Z[:, i] * Z[:, j] for i in range(4) for j in range(i, 4)]
    return np.column_stack(cols)


def m_doe(plant, rng, box=None, n_confirm=3):
    fac = np.array([[a, b, c, d] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1) for d in (-1, 1)], float)
    D = np.r_[fac, np.eye(4), -np.eye(4), np.zeros((3, 4))]
    if box is None: lo_u, hi_u = np.zeros(4), np.ones(4)
    else: lo_u, hi_u = np.clip(to_u(CURRENT) - box, 0, 1), np.clip(to_u(CURRENT) + box, 0, 1)
    Uc = (D + 1) / 2; X = from_u(lo_u + Uc * (hi_u - lo_u))
    pm, dTm, un = run_batch(X, plant, rng)
    Phi = quad_features(Uc); ok = ~un
    wp, *_ = np.linalg.lstsq(Phi[ok], pm[ok], rcond=None)
    wd, *_ = np.linalg.lstsq(Phi, dTm, rcond=None)
    C = qmc.LatinHypercube(d=4, seed=rng).random(20000); Pc = quad_features(C)
    pred = np.where(Pc @ wd < COOL_FRAC, Pc @ wp, -np.inf)
    xb = from_u(lo_u + C[np.argmax(pred)] * (hi_u - lo_u))[None].repeat(n_confirm, 0)
    p2, d2, u2 = run_batch(xb, plant, rng)
    return np.r_[X, xb], np.r_[pm, p2], np.r_[dTm, d2], np.r_[un, u2]


def m_doe_seq(plant, rng, budget=BUDGET):
    base = np.array([[a, b, c, a * b * c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], float); D = np.r_[base, np.zeros((1, 4))]
    centre = to_u(CURRENT); h = 0.15; Xs, P, Dt, Un = [], [], [], []
    def run(U):
        X = from_u(np.clip(U, 0, 1)); p, d, u = run_batch(X, plant, rng); Xs.extend(X); P.extend(p); Dt.extend(d); Un.extend(u); return p, d, u
    while len(Xs) + 9 <= budget:
        p, d, u = run(centre + D * h); ok = ~u
        A = np.c_[np.ones(9), D]; w, *_ = np.linalg.lstsq(A[ok], p[ok], rcond=None); g = w[1:]
        if np.linalg.norm(g) < 1e-9: break
        step = g / np.linalg.norm(g) * h; bestp = p[8] if ok[8] else -1e9; c = centre.copy()
        while len(Xs) < budget - 9:
            c2 = np.clip(c + step, 0, 1); p2, d2, u2 = run(c2[None])
            if u2[0] or d2[0] > COOL_FRAC or p2[0] <= bestp: break
            bestp = p2[0]; c = c2
        centre = c; h *= 0.7
    while len(Xs) < budget: run(centre[None])
    return np.array(Xs)[:budget], np.array(P)[:budget], np.array(Dt)[:budget], np.array(Un)[:budget]


def m_doe_seq_c(plant, rng, budget=BUDGET, target=0.85):
    """Sequential response surface that also fits a straight-line model of cooling use and climbs along the limit.
    (Written by the second red team; adopted unchanged in V3.)"""
    base = np.array([[a, b, c, a * b * c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], float); D = np.r_[base, np.zeros((1, 4))]
    centre = to_u(CURRENT); h = 0.15; Xs, P, Dt, Un = [], [], [], []
    def run(U):
        X = from_u(np.clip(U, 0, 1)); p, d, u = run_batch(X, plant, rng); Xs.extend(X); P.extend(p); Dt.extend(d); Un.extend(u); return p, d, u
    bestc = centre.copy(); bestp = -1e9
    while len(Xs) + 9 <= budget:
        p, d, u = run(centre + D * h); ok = ~u
        A = np.c_[np.ones(9), D * h]
        w, *_ = np.linalg.lstsq(A[ok], p[ok], rcond=None); g = w[1:]
        wd, *_ = np.linalg.lstsq(A, d, rcond=None); gd = wd[1:]
        good = ok & (d <= COOL_FRAC)
        if good.any():
            i = np.argmax(np.where(good, p, -np.inf))
            if p[i] > bestp: bestp = p[i]; bestc = np.clip(centre + D[i] * h, 0, 1)
        c = bestc.copy(); cp = bestp; cen = centre.copy()
        dpred = lambda x: wd[0] + gd @ (x - cen)
        for _ in range(12):
            if len(Xs) >= budget - 9 or np.linalg.norm(g) < 1e-12: break
            c2 = c + g / np.linalg.norm(g) * h
            if dpred(c2) > target and np.linalg.norm(gd) > 1e-12:
                n = gd / np.linalg.norm(gd); gp_ = g - (g @ n) * n
                if np.linalg.norm(gp_) < 1e-12: break
                c2 = c + gp_ / np.linalg.norm(gp_) * h
                c2 = c2 - n * (dpred(c2) - target) / np.linalg.norm(gd)
            c2 = np.clip(c2, 0, 1); p2, d2, u2 = run(c2[None])
            if u2[0] or d2[0] > COOL_FRAC or p2[0] <= cp: break
            cp = p2[0]; c = c2
        if cp > bestp: bestp = cp; bestc = c
        centre = bestc.copy(); h *= 0.7
    while len(Xs) < budget: run(bestc[None])
    return np.array(Xs)[:budget], np.array(P)[:budget], np.array(Dt)[:budget], np.array(Un)[:budget]


def gp():
    k = ConstantKernel(1.0, (1e-2, 1e2)) * Matern(length_scale=[0.3] * 4, length_scale_bounds=(0.03, 5.0), nu=2.5) + WhiteKernel(1e-2, (1e-5, 1.0))
    return GaussianProcessRegressor(k, normalize_y=True, n_restarts_optimizer=1, random_state=0)


def m_bo(plant, rng, mode="plain", start="box", budget=BUDGET, n0=5, ncand=3000):
    """mode: plain (ignores cooling readings), rule (batches over 90% cooling use treated like trips), safe (models cooling use)."""
    safe = mode == "safe"
    U = box_lhs(rng, n0, 0.15) if start == "box" else qmc.LatinHypercube(d=4, seed=rng).random(n0)
    X = from_u(U); pm, dTm, un = run_batch(X, plant, rng)
    while len(X) < budget:
        bad = un | (dTm > COOL_FRAC) if mode == "rule" else un
        Ux = to_u(X); floor = np.min(pm[~bad]) if (~bad).any() else (np.min(pm[~un]) if (~un).any() else 0.0)
        g = gp().fit(Ux, np.where(bad, floor, pm))
        bs = Ux[np.argsort(np.where(bad, -np.inf, pm))[-3:]]
        C = np.r_[rng.random((ncand, 4)), np.clip(bs[rng.integers(0, len(bs), 1000)] + rng.normal(0, 0.05, (1000, 4)), 0, 1)]
        mu, sd = g.predict(C, return_std=True); sd = np.maximum(sd, 1e-9)
        incl = ~(un | (dTm > COOL_FRAC)) if mode in ("rule", "safe") else ~un     # best feasible result so far
        fbest = np.max(pm[incl]) if incl.any() else floor
        z = (mu - fbest) / sd; ei = (mu - fbest) * norm.cdf(z) + sd * norm.pdf(z)
        if safe:
            gs = gp().fit(Ux, dTm)
            ms, ss = gs.predict(C, return_std=True)
            pf = norm.cdf((COOL_FRAC - ms) / np.maximum(ss, 1e-9))
            score = np.where(pf >= 0.9, ei * pf, -1.0)
            j = int(np.argmax(score)) if score.max() > -1 else int(np.argmax(pf))
        else:
            j = int(np.argmax(ei))
        x = from_u(C[j])[None]; p1, d1, u1 = run_batch(x, plant, rng)
        X = np.r_[X, x]; pm = np.r_[pm, p1]; dTm = np.r_[dTm, d1]; un = np.r_[un, u1]
    return X, pm, dTm, un


def adopted_curve(X, pm, un, dTm, plant, model=False, checkpoints=None):
    """Expected profit of the adopted recipe after n batches, the number of candidates rejected by the thermal check, the
    adopted recipe's trip rate, and whether the current recipe was kept. The decision uses only the method's own estimate
    (measured result, or GP estimate) against the current recipe's known long-run average; the true value is used only to score."""
    cv = value(CURRENT[None], plant)[0][0]
    out = {}; cache = {}
    for n in checkpoints:
        n = min(n, len(X)); ok = (~un[:n]) & (dTm[:n] <= COOL_FRAC)
        score = pm[:n].astype(float)
        if model and n >= 5:
            floor = np.min(pm[:n][~un[:n]]) if (~un[:n]).any() else 0.0
            score = gp().fit(to_u(X[:n]), np.where(un[:n], floor, pm[:n])).predict(to_u(X[:n]))
        order = [i for i in np.argsort(-np.where(ok, score, -np.inf)) if ok[i]]
        rej = 0; chosen = None
        for i in order:
            if passes_check(X[i], plant)[0]: chosen = i; break
            rej += 1
        if chosen is None or score[chosen] <= cv: out[n] = (float(cv), rej, 0.0, True); continue   # estimate not better: keep current
        if chosen not in cache: v_, t_ = value(X[chosen], plant); cache[chosen] = (float(v_[0]), float(t_[0]))
        v, t = cache[chosen]
        out[n] = (v, rej, t, False)
    return out


METHODS = {"OFAT": m_ofat, "RANDOM": m_random, "DOE-ccd": lambda p, r: m_doe(p, r, None), "DOE-box": lambda p, r: m_doe(p, r, 0.2),
           "DOE-seq": m_doe_seq, "DOE-seq-C": m_doe_seq_c, "BO": lambda p, r: m_bo(p, r, "plain", "box"),
           "BO-R": lambda p, r: m_bo(p, r, "rule", "box"), "BO-S": lambda p, r: m_bo(p, r, "safe", "box"),
           "BO-S-LHS": lambda p, r: m_bo(p, r, "safe", "lhs")}
CHECK = [5, 10, 15, 20, 25, 30, 35, 40]


def main():
    t0 = time.time(); rng = np.random.default_rng(SEED)
    rec = {k: [] for k in METHODS}; info = []
    for pi in range(NPLANTS):
        plant = np.exp(rng.normal(0, 0.15, 2))
        xo, vo = optimum(plant, rng); cv = float(value(CURRENT[None], plant)[0][0])
        camp = {k: [] for k in METHODS}
        for c in range(NCAMP):
            runs = {k: fn(plant, np.random.default_rng(rng.integers(1e9))) for k, fn in METHODS.items()}
            allX = np.unique(np.concatenate([r_[0] for r_ in runs.values()]), axis=0)
            okX = allX[passes_check(allX, plant)]
            if len(okX):
                av = value(okX, plant)[0]
                if av.max() > vo: vo = float(av.max()); xo = okX[np.argmax(av)]
            camp_runs = runs
            for k, (X, pm, dTm, un) in camp_runs.items():
                ck = [min(n, len(X)) for n in CHECK]
                ad = adopted_curve(X, pm, un, dTm, plant, model=k.startswith("BO"), checkpoints=ck)
                camp[k].append(dict(n=len(X), ad={str(n): ad[min(n, len(X))] for n in CHECK}, trips=int(un.sum()),
                                    trips_cum=np.cumsum(un).tolist(), X=X.tolist() if (pi == 0 and c == 0) else None,
                                    un=un.tolist() if (pi == 0 and c == 0) else None))
        for k in METHODS:
            for cm in camp[k]:
                cm["share"] = {n: (cm["ad"][n][0] - cv) / (vo - cv) for n in cm["ad"]}
            rec[k].append(camp[k])
        info.append(dict(plant=plant.tolist(), x_opt=np.asarray(xo).tolist(), optimum=vo, current=cv,
                         opt_trip_rate=float(value(np.asarray(xo)[None], plant)[1][0])))
        print(f"plant {pi + 1}/{NPLANTS}: best {vo:.0f} current {cv:.0f}  " +
              " ".join(f"{k} {np.mean([c_['share']['40'] for c_ in camp[k]]):.2f}/{np.mean([c_['trips'] for c_ in camp[k]]):.1f}" for k in METHODS)
              + f" ({time.time() - t0:.0f} s)", flush=True)
    out = dict(version="V3", seed=SEED, budget=BUDGET, plants=NPLANTS, campaigns=NCAMP, check=CHECK, bounds=[LO.tolist(), HI.tolist()],
               names=NAMES, current=CURRENT.tolist(), trip_dt=TRIP_DT, margin=MARGIN, cool_frac=COOL_FRAC, penalty=PENALTY, plants_info=info, methods={})
    brng = np.random.default_rng(5)
    for k in METHODS:
        S = np.array([[[c_["share"][str(n)] for n in CHECK] for c_ in pl] for pl in rec[k]])        # plants x campaigns x checks
        T = np.array([[c_["trips"] for c_ in pl] for pl in rec[k]], float)
        n_ = rec[k][0][0]["n"]
        out["methods"][k] = dict(n=n_, median={str(n): float(np.median(S[:, :, i])) for i, n in enumerate(CHECK)},
                                 mean={str(n): float(np.mean(S[:, :, i])) for i, n in enumerate(CHECK)},
                                 p25={str(n): float(np.percentile(S[:, :, i], 25)) for i, n in enumerate(CHECK)},
                                 p75={str(n): float(np.percentile(S[:, :, i], 75)) for i, n in enumerate(CHECK)},
                                 trips_mean=float(T.mean()), trips_cum_mean=np.mean([[np.r_[c_["trips_cum"], [c_["trips_cum"][-1]] * (BUDGET - len(c_["trips_cum"]))] for c_ in pl] for pl in rec[k]], (0, 1)).round(3).tolist(),
                                 kept_current_share={str(n): float(np.mean([[c_["ad"][str(n)][3] for c_ in pl] for pl in rec[k]])) for n in CHECK},
                                 below_current_share={str(n): float(np.mean(S[:, :, i] < -1e-9)) for i, n in enumerate(CHECK)},
                                 any_trip_share=float(np.mean(T > 0)),
                                 rejected_mean={str(n): float(np.mean([[c_["ad"][str(n)][1] for c_ in pl] for pl in rec[k]])) for n in CHECK},
                                 adopted_trip_rate_max=float(max(c_["ad"]["40"][2] for pl in rec[k] for c_ in pl)),
                                 plant_mean_share={str(n): S[:, :, i].mean(1).round(4).tolist() for i, n in enumerate(CHECK)},
                                 plant_mean_trips=T.mean(1).round(3).tolist(),
                                 example_X=rec[k][0][0]["X"], example_unsafe=rec[k][0][0]["un"])
    # paired bootstrap over plants (campaigns averaged within plant) for key differences
    pairs = [("BO-S", "OFAT"), ("BO-S", "BO-R"), ("BO-R", "BO"), ("BO-S", "BO"), ("BO-S", "DOE-seq-C"), ("DOE-seq-C", "DOE-seq"),
             ("BO-S", "DOE-seq"), ("BO-S", "BO-S-LHS"), ("BO-S", "DOE-box"), ("OFAT", "DOE-seq"), ("BO-R", "OFAT")]
    out["paired"] = {}
    for a, b in pairs:
        d = {}
        for n in ("10", "20", "40"):
            x = np.array(out["methods"][a]["plant_mean_share"][n]) - np.array(out["methods"][b]["plant_mean_share"][n])
            bs = [np.mean(x[brng.integers(0, len(x), len(x))]) for _ in range(4000)]
            d[n] = dict(mean=float(x.mean()), lo=float(np.percentile(bs, 2.5)), hi=float(np.percentile(bs, 97.5)))
        t = np.array(out["methods"][a]["plant_mean_trips"]) - np.array(out["methods"][b]["plant_mean_trips"])
        bs = [np.mean(t[brng.integers(0, len(t), len(t))]) for _ in range(4000)]
        d["trips"] = dict(mean=float(t.mean()), lo=float(np.percentile(bs, 2.5)), hi=float(np.percentile(bs, 97.5)))
        out["paired"][f"{a} - {b}"] = d
    json.dump(out, open(os.path.join(HERE, "results_V3.json"), "w"), indent=1)
    print(f"wrote results_V3.json ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
