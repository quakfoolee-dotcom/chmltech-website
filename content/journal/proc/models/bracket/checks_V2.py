"""Extra checks for paper B5 (V2, Dec 22 2026), added after a check of the model and text. Run after design_V1.py and topo_V1.py: python3 checks_V2.py  (about 25 minutes, two cores)
  buckling    linear buckling of the finished plates (Morley plate elements), weld edge clamped, pin free or held sideways; and the lightest simple shape that also keeps a buckling factor of 3
  scaled      spread designs with the thickness rule (no AI)
  margins     one-shot models asked to stay 0, 5 or 10% inside the limits; and shapes picked at random instead of for low weight, set to the predicted limit
  start       one dimension at a time from another first sketch, and with the thickness first
  mesh        peak stress of the best simple shape on finer meshes"""
import json, sys, time, numpy as np
from multiprocessing import Pool
from design_V1 import *
import topo_V1 as tp
from fea import E, NU, C1, C2, mesh, outline, holes, lower, XP, run
from skfem import ElementTriMorley, BilinearForm, Basis, MeshTri
from skfem.helpers import dd, ddot, trace, grad, sym_grad
from scipy.sparse.linalg import eigsh
R1 = json.load(open("results_V1.json")); M0 = min(a["y"][0] for a in R1["ref"]); BEST = min(R1["ref"], key=lambda a: a["y"][0])["d"]; LIM = np.log([SMAX, DMAX]); ratio = lambda y: max(y[1] / SMAX, y[2] / DMAX)


@BilinearForm
def bend(u, v, w): a, b = dd(u), dd(v); return E * w.t ** 3 / 12 / (1 - NU ** 2) * ((1 - NU) * ddot(a, b) + NU * trace(a) * trace(b))
@BilinearForm
def geo(u, v, w): a, b = grad(u), grad(v); return -(w.sx * a[0] * b[0] + w.sy * a[1] * b[1] + w.sxy * (a[0] * b[1] + a[1] * b[0])) * w.t


def factor(m, t, sx, sy, sxy, fix):                       # load factor at which the flat plate buckles
    B = Basis(m, ElementTriMorley(), intorder=4); K = bend.assemble(B, t=t); G = geo.assemble(B, t=t, sx=sx, sy=sy, sxy=sxy); I = np.setdiff1d(np.arange(B.N), fix(B)); mu = eigsh(G[I][:, I].tocsc(), k=2, M=K[I][:, I].tocsc(), which="LA", tol=1e-7, return_eigenvectors=False); return float(1 / mu.max())


def plate(m, t, pin):                                     # stress, deflection, area, buckling factor with the pin free and held sideways
    s, d, A, vm, X, u, B = run(m, t, pin, field=True); g = sym_grad(B.interpolate(u)); f = [np.asarray(x) for x in (C1 * (g[0, 0] + NU * g[1, 1]), C1 * (g[1, 1] + NU * g[0, 0]), C2 * g[0, 1])]
    weld = lambda B: B.get_dofs(lambda x: x[0] < 1e-6).all(); held = lambda B: np.r_[weld(B), B.get_dofs(lambda x: abs(np.hypot(x[0] - pin[0], x[1] - pin[1]) - pin[2]) < .25).all("u")]
    return dict(stress=float(s), defl=float(d), area=float(A), free=factor(m, t, *f, weld), held=factor(m, t, *f, held))


def simple(d, hs=6., hf=2.2): d = np.array(d, float); p = (XP, lower(XP, *d[:3]) / 2, RP); return dict(d=d.tolist(), **plate(mesh(outline(d), holes(d) + [p], hs, hf), d[5], p))


def buckling(_):
    o = {}; sq = MeshTri.init_tensor(np.linspace(0, 200, 25), np.linspace(0, 200, 25)); z = np.asarray(Basis(sq, ElementTriMorley(), intorder=4).global_coordinates()[0]) * 0; o["square"] = [factor(sq, 5., z - 1, z, z, lambda B: B.get_dofs().all("u")), float(4 * np.pi ** 2 * E * 25 / 12 / (1 - NU ** 2) / 200 ** 2)]
    st = list(R1["start"]["d"]); o["sketch"] = simple(st); st[5] = 12 * ratio(R1["start"]["y"]); o["sketch thin"] = simple(st); o["best"] = simple(BEST); b = list(BEST); b[5] = 6.; o["best 6 mm"] = simple(b)
    T = min(json.load(open("topo_V1.json")), key=lambda t: t["fine"]["mass"]); o["free form"] = dict(t=T["fine"]["t"], mass=T["fine"]["mass"], **plate(tp.meshpoly(np.array(T["outline"]), [np.array(h) for h in T["holes"]], 5., 2.2), T["fine"]["t"], (*tp.PIN, 12.))); return "buckling", o


def braced(a):                                            # lightest simple shape with a buckling factor of at least 'need3' and the pin free sideways; the factor grows with the cube of the thickness
    lam, seed = a; n = [0]
    def ev(d, hs=11., hf=3.5): q = simple(d, hs, hf); return q, max(5., 8 * q["stress"] / SMAX, 8 * q["defl"] / DMAX, 8 * (lam / q["free"]) ** (1 / 3))
    def g(u):
        d = np.r_[un(np.r_[u, 0])[:5], 8.]
        if not ok_shape(d): return 50 + abs(u - .5).sum()
        n[0] += 1; q, t = ev(d); return q["area"] * t * RHO
    r = differential_evolution(g, [(0, 1)] * 5, maxiter=30, popsize=7, seed=seed, polish=False, tol=1e-6); d = np.r_[un(np.r_[r.x, 0])[:5], 8.]; q, t = ev(d, 6., 2.2); d[5] = t; q = simple(d); return "braced", dict(lam=lam, seed=seed, mass=float(mass(d)), runs=n[0], **q)


def fitted(kind, U, T, r):
    if kind == "gp": g = [gp(U, T[:, j], r) for j in (0, 1)]; return lambda u: np.column_stack([a.predict(u) for a in g])
    mu, sd = T.mean(0), T.std(0); g = [MLPRegressor(hidden_layer_sizes=(24, 24), alpha=1e-2, solver="lbfgs", max_iter=600, random_state=s).fit(U, (T - mu) / sd) for s in range(5)]; return lambda u: np.mean([a.predict(u) for a in g], 0) * sd + mu


def margins(a):
    N, s = a; r = np.random.default_rng([s, N, 5]); X = sample(N - 1, r); Y = np.array([bracket(x) for x in X]); t = np.array([need(y, x[5]) for x, y in zip(X, Y)]); m = [mass(np.r_[x[:5], q]) for x, q in zip(X, t) if q <= HI[5]]; o = dict(N=N, s=s, scaled=float(min(m) / M0 - 1))
    if N not in (25, 80): return "margins", o
    U = (X - LO) / (HI - LO); T = np.log(Y[:, 1:])
    for kind in ("gp", "nn"):
        p = fitted(kind, U, T, r)
        for g in (0., .05, .10): l = LIM + np.log(1 - g); d = un(search(lambda u, d: masses(d) + 60 * np.maximum(p(u) - l, 0).sum(1), r)); y = bracket(d); o[f"{kind}|{g:.2f}"] = [ratio(y), float(y[0] / M0 - 1)]
        q = []
        for c in sample(6, r):                            # shapes not picked for low weight: thickness set so that the model predicts exactly the limit
            f = lambda th: np.exp((p(((np.r_[c[:5], th] - LO) / (HI - LO))[None]) - LIM).max()); lo, hi = LO[5], HI[5]
            if f(lo) < 1 or f(hi) > 1: continue
            for _ in range(18): md = (lo + hi) / 2; lo, hi = (md, hi) if f(md) > 1 else (lo, md)
            q.append(float(ratio(bracket(np.r_[c[:5], hi]))))
        o[f"{kind}|random"] = q
    return "margins", o


def start(a):                                             # one dimension at a time from another sketch or in another order
    nm, s = a; x = np.array([260., 200., 90., 15., 12., 12.]) if nm == "deep" else START.copy(); r = np.random.default_rng([s, 0, 5]); od = r.permutation(6) if nm != "thickness first" else np.r_[5, r.permutation(5)]; f = Log(); y = f(x); st = .25 * (HI - LO); cur = y[0]; sg = [-1, -1, -1, 1, 1, -1]
    while len(f.X) < 80:
        go = False
        for j in od:
            if len(f.X) >= 80: break
            z = x.copy(); z[j] = np.clip(z[j] + sg[j] * st[j], LO[j], HI[j])
            if z[j] == x[j] or not ok_shape(z): continue
            y = f(z)
            if feas(y): x, cur, go = z, y[0], True
        if not go:
            st = st * .5
            if st.max() < .5: break
    return "start", dict(start=nm, s=s, over=float(cur / M0 - 1), t=float(x[5]))


def finer(h): d = np.array(BEST); return "mesh", dict(h=h, y=[float(v) for v in bracket(d, 5. if h > .8 else 4., h)])


if __name__ == "__main__":
    t = time.time(); J = [(buckling, 0)] + [(finer, h) for h in (2.2, 1., .5)] + [(start, (n, s)) for n in ("deep", "thickness first") for s in range(20)] + [(margins, (N, s)) for N in (80, 40, 25, 15) for s in range(20)] + [(braced, (3., s)) for s in (0, 1)] + [(braced, (1.67, 0))]
    from ckpt import Keep; kp = Keep("checks.keep"); o = []
    with Pool(2) as p:
        for f in (buckling, finer, start, braced, margins): o += kp.run(p, f, [a for g, a in J if g is f])
    out = {}
    for k, v in o: out.setdefault(k, []).append(v)
    json.dump(out, open("checks_V2.json", "w")); print(json.dumps(out["buckling"], indent=0)); print([(b["lam"], round(b["mass"], 3), np.round(b["d"], 1).tolist(), round(b["free"], 2), round(b["stress"]), round(b["defl"], 3), b["runs"]) for b in out["braced"]]); print(out["mesh"])
    for n in ("deep", "thickness first"): print(n, np.percentile([a["over"] for a in out["start"] if a["start"] == n], [0, 50, 100]).round(3))
    for N in (15, 25, 40, 80):
        q = [a for a in out["margins"] if a["N"] == N]; print(N, "scaled", np.percentile([a["scaled"] for a in q], [0, 50, 100]).round(3))
        if N in (25, 80):
            for k in ("gp", "nn"): print("  ", k, [(g, sum(a[f"{k}|{g}"][0] <= 1 for a in q), round(np.median([a[f"{k}|{g}"][0] for a in q]), 3)) for g in ("0.00", "0.05", "0.10")], "random shapes pass", np.mean([v <= 1 for a in q for v in a[f"{k}|random"]]).round(2), sum(len(a[f"{k}|random"]) for a in q))
    print(time.time() - t)
