"""Finding a light bracket with few finite element runs (paper B5). Needs fea.py. Run: python3 design_V1.py  (about 30 minutes, two cores)
Each method may use N finite element runs; its answer is the lightest design that a run has shown to be strong and stiff enough."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np, json, sys, time, warnings
from multiprocessing import Pool
from scipy.stats import norm, qmc
from scipy.optimize import differential_evolution
from sklearn.gaussian_process import GaussianProcessRegressor as GPR
from sklearn.gaussian_process.kernels import RBF, ConstantKernel as CK, WhiteKernel as WK
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import Ridge
import fea
from fea import LO, HI, SMAX, DMAX, RHO, L, RP, bracket, ok_shape
warnings.filterwarnings("ignore"); BUD = (15, 25, 40, 80)


def mass(d):                                              # known without a finite element run
    h0, hm, h1, r1, r2, t = d; return (L * (h0 + 4 * hm + h1) / 6 - np.pi * (r1 ** 2 + r2 ** 2 + RP ** 2)) * t * RHO


un = lambda u: LO + (HI - LO) * np.asarray(u)
feas = lambda y: y[1] <= SMAX and y[2] <= DMAX


def sample(n, r):                                         # Latin hypercube, invalid shapes redrawn
    X = un(qmc.LatinHypercube(6, seed=r).random(n)); 
    for i in range(n):
        while not ok_shape(X[i]): X[i] = un(r.random(6))
    return X


class Log:                                                # counts runs and remembers the lightest proven design after each
    def __init__(s): s.X, s.Y, s.best = [], [], []
    def __call__(s, d):
        y = bracket(d); s.X.append(np.array(d)); s.Y.append(y); b = s.best[-1] if s.best else np.inf; s.best.append(min(b, y[0]) if feas(y) else b); return y


START = np.array([200., 140., 75., 15., 12., 12.])        # a safe first sketch


def hand(N, r, scale=False):                              # one dimension at a time, keeping a change when it is lighter and still passes
    f = Log(); x = START.copy(); y = f(x); st = .25 * (HI - LO); cur = y[0]; od = r.permutation(5 if scale else 6); sg = {0: -1, 1: -1, 2: -1, 3: 1, 4: 1, 5: -1}
    if scale: x[5] = need(y, x[5]); cur = mass(x)
    while len(f.X) < N:
        any_ = False
        for j in od:
            if len(f.X) >= N: break
            z = x.copy(); z[j] = np.clip(z[j] + sg[j] * st[j], LO[j], HI[j])
            if z[j] == x[j] or not ok_shape(z) or (not scale and mass(z) >= cur): sg[j] = sg[j] if not scale else -sg[j]; continue
            y = f(z)
            if scale:
                z[5] = need(y, z[5]); m = mass(z); good = m < cur and z[5] <= HI[5]
            else: m, good = y[0], feas(y)
            if good: x, cur, any_ = z, m, True
            elif scale: sg[j] = -sg[j]
        if not any_:
            st *= .5
            if st.max() < .5: break
    return f, x, cur


need = lambda y, t: max(LO[5], t * max(y[1] / SMAX, y[2] / DMAX) * 1.002)   # stress and deflection of a plate vary as 1/thickness, so one run gives the thickness needed


def gp(X, y, r):
    k = CK(1., (1e-2, 1e2)) * RBF(np.ones(X.shape[1]), (.1, 20)) + WK(1e-4, (1e-7, 1e-1)); return GPR(k, normalize_y=True, n_restarts_optimizer=1, random_state=int(r.integers(1e6))).fit(X, y)


def masses(D): return (L * (D[:, 0] + 4 * D[:, 1] + D[:, 2]) / 6 - np.pi * (D[:, 3] ** 2 + D[:, 4] ** 2 + RP ** 2)) * D[:, 5] * RHO


def search(obj, r, dim=6):                                # minimise a cheap function over valid shapes: 3,000 spread candidates, then five rounds of smaller moves round the best 20
    full = lambda U: un(np.column_stack([U, np.zeros(len(U))])) if dim == 5 else un(U)
    def go(U):
        U = U[[ok_shape(d) for d in full(U)]]; D = full(U)
        if dim == 5: D[:, 5] = 10.
        return U, obj(U, D)
    U, v = go(r.random((3000, dim))); sd = .12
    for _ in range(5): k = np.argsort(v)[:20]; W, w = go(np.clip(np.repeat(U[k], 25, 0) + r.normal(0, sd, (500, dim)) * (r.random((500, dim)) < .6), 0, 1)); U, v = np.vstack([U[k], W]), np.r_[v[k], w]; sd *= .5
    return U[np.argmin(v)]


def oneshot(N, r, kind, k=0.):                            # N-1 runs spread over the space, a model, its optimum, and one run to check it
    f = Log(); X = sample(N - 1, r); Y = np.array([f(x) for x in X]); U = (X - LO) / (HI - LO); T = np.log(Y[:, 1:])
    if kind == "quad": pf = PolynomialFeatures(2); m = Ridge(1e-3).fit(pf.fit_transform(U), T); pr = lambda u: (m.predict(pf.transform(u)), np.zeros((len(u), 2)))
    if kind == "gp":
        g = [gp(U, T[:, j], r) for j in (0, 1)]
        def pr(u): z = [a.predict(u, return_std=True) for a in g]; return np.column_stack([z[0][0], z[1][0]]), np.column_stack([z[0][1], z[1][1]])
    if kind == "nn":
        mu, sd = T.mean(0), T.std(0); g = [MLPRegressor(hidden_layer_sizes=(24, 24), alpha=1e-2, solver="lbfgs", max_iter=600, random_state=s).fit(U, (T - mu) / sd) for s in range(5)]
        def pr(u): z = np.array([a.predict(u) for a in g]) * sd + mu; return z.mean(0), z.std(0)
    lim = np.log([SMAX, DMAX])
    def obj(u, d): a, s = pr(u); return masses(d) + 60 * np.maximum(a + k * s - lim, 0).sum(1)
    u = search(obj, r); d = un(u); a = pr(u[None])[0][0]; y = f(d); return f, dict(pred=np.exp(a).tolist(), real=[y[1], y[2]], mass=y[0], ok=bool(feas(y)))


def sequential(N, r, n0=12, scale=False):                 # each run is placed where the expected saving in mass is largest, given the chance that the design passes
    f = Log(); rec = []; D = 5 if scale else 6; lim = np.log([SMAX, DMAX])
    X = sample(min(n0, N), r)
    if scale: X[:, 5] = 10.
    for x in X: f(x)
    if scale:                                             # model the thickness needed; every run then yields a design that just passes
        for x, y in zip(f.X, f.Y): z = x.copy(); z[5] = need(y, 10.); rec.append((mass(z) if z[5] <= HI[5] else np.inf, z))
    while len(f.X) < N:
        U = (np.array(f.X) - LO)[:, :D] / (HI - LO)[:D]; Y = np.array(f.Y)
        if scale:
            t = np.log(np.array([max(y[1] / SMAX, y[2] / DMAX) for y in Y])); g = gp(U, t, r); b = min(a[0] for a in rec); b = b if np.isfinite(b) else 9.
            def obj(u, d):
                m, s = g.predict(u, return_std=True); lm = np.log(np.maximum(10 * np.exp(m), LO[5]) * masses(d) / 10); s = np.maximum(s, 1e-6); z = (np.log(b) - lm) / s; return -((np.log(b) - lm) * norm.cdf(z) + s * norm.pdf(z))
            u = search(obj, r, 5); x = np.r_[un(np.r_[u, 0])[:5], 10.]; y = f(x); z = x.copy(); z[5] = need(y, 10.); rec.append((mass(z) if z[5] <= HI[5] else np.inf, z))
        else:
            T = np.log(Y[:, 1:]); g = [gp(U, T[:, j], r) for j in (0, 1)]; b = f.best[-1]; b = b if np.isfinite(b) else mass(HI)
            def obj(u, d):
                p = 1.
                for a, l in zip(g, lim): m, s = a.predict(u, return_std=True); p = p * norm.cdf((l - m) / np.maximum(s, 1e-6))
                q = b - masses(d); return np.where(q > 0, -q * p, -q * .001)
            f(un(search(obj, r)))
    if scale: f.best = np.minimum.accumulate([a[0] for a in rec]).tolist(); i = int(np.argmin([a[0] for a in rec])); return f, rec[i][1]
    return f, None


def job(a):
    kind, N, s = a; r = np.random.default_rng([s, N if kind in ("quad", "gp", "gp2", "nn", "nn2", "random") else 0, 5]); t = time.time(); ex = {}
    if kind == "hand": f, x, c = hand(N, r)
    elif kind == "handscale": f, x, c = hand(N, r, True); y = bracket(x); ex = dict(final=mass(x), check=[y[1], y[2]])
    elif kind == "random": f = Log(); [f(x) for x in sample(N, r)]
    elif kind in ("quad", "gp", "nn"): f, ex = oneshot(N, r, kind)
    elif kind in ("gp2", "nn2"): f, ex = oneshot(N, r, kind[:2], 2.)
    elif kind == "seq": f, _ = sequential(N, r)
    elif kind == "seqscale": f, x = sequential(N, r, 10, True); y = bracket(x); ex = dict(final=mass(x), check=[y[1], y[2]])
    b = list(f.best) + [f.best[-1]] * (N - len(f.best)); return dict(kind=kind, N=N, seed=s, best=[None if not np.isfinite(v) else float(v) for v in b], runs=len(f.X), sec=time.time() - t, **ex)


def reference(s):                                         # the best design found with thousands of runs, using the thickness rule
    n = [0]
    def g(u):
        d = np.r_[un(np.r_[u, 0])[:5], 10.]
        if not ok_shape(d): return 50 + abs(u - .5).sum()
        n[0] += 1; d[5] = need(bracket(d), 10.); return mass(d) + 20 * max(0, d[5] - HI[5])
    o = differential_evolution(g, [(0, 1)] * 5, maxiter=40, popsize=10, tol=1e-7, seed=s, polish=False); d = np.r_[un(np.r_[o.x, 0])[:5], 10.]; d[5] = need(bracket(d), 10.); return dict(d=d.tolist(), y=[float(v) for v in bracket(d)], fine=[float(v) for v in bracket(d, 5., 1.)], runs=n[0])


if __name__ == "__main__":
    t = time.time(); test = sys.argv[1:] == ["test"]; NS = 1 if test else 20
    J = [(k, N, s) for k in ("quad", "gp", "gp2", "nn", "nn2", "random") for N in BUD for s in range(NS)] + [(k, 80, s) for k in ("hand", "handscale", "seq", "seqscale") for s in range(NS)]
    with Pool(2) as p:
        ref = p.map(reference, range(1 if test else 3), chunksize=1); print(ref, time.time() - t, flush=True); o = p.map(job, sorted(J, key=lambda a: -a[1]), chunksize=1)
    json.dump(dict(ref=ref, runs=o, start=dict(d=START.tolist(), y=[float(v) for v in bracket(START)])), open("test.json" if test else "results_V1.json", "w")); m0 = min(a["y"][0] for a in ref); print("reference", m0, "start", bracket(START))
    for k in ("hand", "random", "quad", "gp", "gp2", "nn", "nn2", "seq", "handscale", "seqscale"):
        for N in BUD:
            q = [a for a in o if a["kind"] == k and a["N"] == (80 if k in ("hand", "handscale", "seq", "seqscale") else N)]; b = [a["best"][N - 1] for a in q]; z = [v / m0 for v in b if v]
            print(f"{k:10s} N={N:3d} over best {100 * (np.median(z) - 1) if z else np.nan:6.1f}% (worst {100 * (max(z) - 1) if z else np.nan:6.1f}%) none {sum(v is None for v in b)}", "optimum passed %d/%d" % (sum(a["ok"] for a in q), len(q)) if "ok" in q[0] else "", f"{np.mean([a['sec'] for a in q]):.1f}s")
    print(time.time() - t)
