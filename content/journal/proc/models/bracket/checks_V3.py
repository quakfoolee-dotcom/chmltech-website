"""Further checks for paper B5 (V3, Dec 26 2026), after a further check of the model and text. Run after checks_V2.py: python3 checks_V3.py  (about 20 minutes, two cores)
  local     a search without a model: 10 spread designs, then random steps round the best one, every design scaled to the thickness it needs; 100 repeats
  tilt      buckling factor when the pin is held sideways at its loaded lowest point only, so that the plate can tilt in the fork
  third     the first sketch scaled for stress, deflection and a buckling factor of 3 with the pin free
  shop      plate to buy (bounding rectangle), length of weld, and the highest stress in the first 6 mm next to the weld, which the search leaves out
  pin       peak stress of the best simple shape when the pin presses evenly instead of most at its lowest point"""
from checks_V2 import *
import fea
from skfem import FacetBasis, LinearForm


def steps(s):
    r = np.random.default_rng([s, 80, 11]); rec = []; full = lambda x: np.r_[x, 10.]
    def ev(x): y = bracket(full(x)); t = need(y, 10.); m = mass(np.r_[x, t]) if t <= HI[5] else np.inf; rec.append(m); return m
    X = sample(10, r)[:, :5]; v = [ev(x) for x in X]; x, b = X[int(np.argmin(v))], min(v); sd, miss = .15, 0
    while len(rec) < 80:
        z = np.clip(x + r.normal(0, sd, 5) * (HI - LO)[:5], LO[:5], HI[:5])
        if not ok_shape(full(z)): continue
        m = ev(z)
        if m < b: x, b, miss = z, m, 0
        else:
            miss += 1
            if miss == 6: sd, miss = sd * .6, 0
    return "local", (np.minimum.accumulate(rec) / M0 - 1).tolist()


def parts():                                              # mesh, thickness, pin and outline of the finished designs
    sk = list(R1["start"]["d"]); th = sk[:5] + [12 * ratio(R1["start"]["y"])]; T = min(json.load(open("topo_V1.json")), key=lambda t: t["fine"]["mass"]); o = {}
    for k, d in (("sketch", sk), ("sketch thin", th), ("best", list(BEST)), ("best 6 mm", list(BEST[:5]) + [6.])): d = np.array(d); p = (XP, lower(XP, *d[:3]) / 2, RP); o[k] = (lambda hf, d=d, p=p: mesh(outline(d), holes(d) + [p], 6., hf), d[5], p, np.array(outline(d)))
    o["free form"] = (lambda hf: tp.meshpoly(np.array(T["outline"]), [np.array(h) for h in T["holes"]], 5., hf), T["fine"]["t"], (*tp.PIN, 12.), np.array(T["outline"])); return o


def tilt(m, t, pin):
    s, d, A, vm, X, u, B = run(m, t, pin, field=True); g = sym_grad(B.interpolate(u)); f = [np.asarray(x) for x in (C1 * (g[0, 0] + NU * g[1, 1]), C1 * (g[1, 1] + NU * g[0, 0]), C2 * g[0, 1])]; k = int(np.argmin(np.hypot(m.p[0] - pin[0], m.p[1] - pin[1] + pin[2])))
    q = np.asarray(X[0]) <= 6; return dict(tilt=factor(m, t, *f, lambda B: np.r_[B.get_dofs(lambda x: x[0] < 1e-6).all(), B.nodal_dofs[0, k]]), free=factor(m, t, *f, lambda B: B.get_dofs(lambda x: x[0] < 1e-6).all()), weldstress=float(vm[q].max()))


def even(d, hf):                                          # as fea.run, with an even pressure on the lower half of the hole
    d = np.array(d); a, b, r = pin = (XP, lower(XP, *d[:3]) / 2, RP); m = mesh(outline(d), holes(d) + [pin], 5., hf); e = fea.ElementVector(fea.ElementTriP2()); B = Basis(m, e, intorder=4); K = fea.stiff.assemble(B) * d[5]
    F = FacetBasis(m, e, facets=m.facets_satisfying(lambda x: (np.abs(np.hypot(x[0] - a, x[1] - b) - r) < .25) & (x[1] < b), boundaries_only=True)); f = LinearForm(lambda v, w: v[0] * (w.x[0] - a) / r + v[1] * (w.x[1] - b) / r).assemble(F); f *= fea.P / abs(f[B.nodal_dofs[1]].sum() + f[B.facet_dofs[1]].sum())
    u = fea.solve(*fea.condense(K, f, D=B.get_dofs(lambda x: x[0] < 1e-6).all())); s = sym_grad(B.interpolate(u)); x, y, z = C1 * (s[0, 0] + NU * s[1, 1]), C1 * (s[1, 1] + NU * s[0, 0]), C2 * s[0, 1]; vm = np.sqrt(x ** 2 - x * y + y ** 2 + 3 * z ** 2); return float(vm[np.asarray(B.global_coordinates()[0]) > 6].max())


if __name__ == "__main__":
    t0 = time.time(); out = {}
    with Pool(2) as p: out["local"] = [v for _, v in p.map(steps, range(100), chunksize=1)]
    for N in (15, 25, 40, 80): v = [a[N - 1] for a in out["local"]]; print(N, "local steps: median", round(float(np.median(v)), 3), "worst", round(max(v), 3))
    out["finished"] = {}
    for k, (mk, t, pin, o) in parts().items():
        w = o[np.abs(o[:, 0]) < 1e-6][:, 1]; q = tilt(mk(2.2), t, pin); q["t"] = float(t); q["blank"] = float(np.ptp(o[:, 0]) * np.ptp(o[:, 1]) * t * RHO); c = np.r_[o, o[:1]]; q["weld"] = float(sum(abs(a[1] - b[1]) for a, b in zip(c[:-1], c[1:]) if abs(a[0]) < 1e-6 and abs(b[0]) < 1e-6)); q["corner"] = [tilt(mk(h), t, pin)["weldstress"] for h in (2.2, 1.)]; out["finished"][k] = q; print(k, q, flush=True)
    d = list(R1["start"]["d"]); y = R1["start"]["y"]; lam = simple(d)["free"]; d[5] = 12 * max(ratio(y), (3 / lam) ** (1 / 3)); out["third"] = dict(mass=float(mass(np.array(d))), **simple(d)); print("sketch scaled with buckling", out["third"])
    out["pin"] = dict(cosine=[float(bracket(np.array(BEST), 5., h)[1]) for h in (2.2, 1.)], even=[even(BEST, h) for h in (2.2, 1.)]); print(out["pin"]); json.dump(out, open("checks_V3.json", "w")); print(time.time() - t0)
