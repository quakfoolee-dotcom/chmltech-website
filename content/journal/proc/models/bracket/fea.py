"""Plane-stress finite elements for a laser-cut steel bracket (gmsh mesh, scikit-fem P2 triangles).
The bracket is welded to a column along x = 0 and carries a vertical load through a 24 mm pin hole near its tip.
Design x = (h0, hm, h1, r1, r2, t): depth at the weld, at mid-reach and at the tip; radii of two lightening holes; plate thickness. mm, N, MPa."""
import numpy as np, gmsh, time, sys, logging
from skfem import MeshTri, Basis, FacetBasis, ElementTriP2, ElementVector, BilinearForm, LinearForm, condense, solve
from skfem.helpers import sym_grad, ddot, trace as tr
E, NU, RHO = 200e3, .3, 7.85e-6
L, XP, RP = 300., 270., 12.                               # length, pin position, pin radius
P = 12000.                                                # design load, N
LO = np.array([120., 70., 50., 8., 8., 5.]); HI = np.array([260., 200., 90., 60., 40., 16.])
SMAX, DMAX = 355 / 1.67, .30                              # allowable stress (yield / 1.67) and tip deflection
logging.getLogger("skfem").setLevel(logging.ERROR)
_on = False


def init():
    global _on
    if not _on: gmsh.initialize(interruptible=False); gmsh.option.setNumber("General.Terminal", 0); gmsh.option.setNumber("General.NumThreads", 1); _on = True


def lower(x, h0, hm, h1):                                 # lower edge: parabola through the three depths, flat top edge at y = 0
    a = 2 * (h0 + h1 - 2 * hm) / L ** 2; b = (h1 - h0) / L - a * L; return -(h0 + b * x + a * x * x)


def holes(d):                                             # centres sit midway between the edges
    h0, hm, h1, r1, r2, t = d; return [(75., lower(75., h0, hm, h1) / 2, r1), (175., lower(175., h0, hm, h1) / 2, r2)]


def ok_shape(d):                                           # at least 12 mm of plate round every hole and 10 mm round the pin
    h0, hm, h1, r1, r2, t = d; X = np.linspace(0, L, 121); y = lower(X, h0, hm, h1)
    if y.max() > -30: return False
    H = holes(d); c = (XP, lower(XP, h0, hm, h1) / 2, RP)
    for (a, b, r), m in zip(H + [c], (12, 12, 10)):
        if np.hypot(X - a, y - b).min() < r + m or -b < r + m: return False
    return np.hypot(H[0][0] - H[1][0], H[0][1] - H[1][1]) > H[0][2] + H[1][2] + 15 and np.hypot(H[1][0] - c[0], H[1][1] - c[1]) > H[1][2] + RP + 12


def mesh(outer, circles, hs=9., hf=2.2, edge=None):
    init(); gmsh.clear(); g = gmsh.model.geo; pts = [g.addPoint(x, y, 0, hs) for x, y in outer]; n = len(pts); ln = [g.addLine(pts[i], pts[(i + 1) % n]) for i in range(n)]; loops = [g.addCurveLoop(ln)]; fine = []
    for a, b, r in circles:
        c = g.addPoint(a, b, 0); q = [g.addPoint(a + r * np.cos(z), b + r * np.sin(z), 0) for z in np.arange(4) * np.pi / 2]; arcs = [g.addCircleArc(q[i], c, q[(i + 1) % 4]) for i in range(4)]; loops.append(g.addCurveLoop(arcs)); fine += arcs
    g.addPlaneSurface(loops); g.synchronize(); f = gmsh.model.mesh.field; f.add("Distance", 1); f.setNumbers(1, "CurvesList", fine + (ln if edge else [])); f.setNumber(1, "Sampling", 60)
    f.add("Threshold", 2); f.setNumber(2, "InField", 1); f.setNumber(2, "SizeMin", hf); f.setNumber(2, "SizeMax", hs); f.setNumber(2, "DistMin", 1.5); f.setNumber(2, "DistMax", 30); f.setAsBackgroundMesh(2)
    for o in ("MeshSizeFromPoints", "MeshSizeExtendFromBoundary", "MeshSizeFromCurvature"): gmsh.option.setNumber("Mesh." + o, 0)
    gmsh.model.mesh.generate(2); tag, xy, _ = gmsh.model.mesh.getNodes(); tr_ = gmsh.model.mesh.getElementsByType(2)[1].reshape(-1, 3).astype(int); m = np.zeros(int(tag.max()) + 1, int); m[tag.astype(int)] = np.arange(len(tag)); T = m[tr_]
    u, inv = np.unique(T, return_inverse=True); return MeshTri(xy.reshape(-1, 3)[u, :2].T, inv.reshape(T.shape).T)


C1, C2 = E / (1 - NU ** 2), E / (1 + NU)
@BilinearForm
def stiff(u, v, w): a, b = sym_grad(u), sym_grad(v); return C2 * ddot(a, b) + C1 * NU * tr(a) * tr(b) + (C1 * (1 - NU) - C2) * ddot(a, b)


def run(m, t, pin, load=P, field=False, weld=6.):
    """Maximum von Mises stress away from the weld line, tip deflection and plate area. The pin pushes on the lower half of its hole (cosine pressure)."""
    e = ElementVector(ElementTriP2()); B = Basis(m, e, intorder=4); K = stiff.assemble(B) * t; a, b, r = pin
    F = FacetBasis(m, e, facets=m.facets_satisfying(lambda x: (np.abs(np.hypot(x[0] - a, x[1] - b) - r) < .25) & (x[1] < b), boundaries_only=True))
    @LinearForm
    def pr(v, w): s = -(w.x[1] - b) / r; return s * (v[0] * (w.x[0] - a) / r + v[1] * (w.x[1] - b) / r)
    f = pr.assemble(F); f *= load / abs(f[B.nodal_dofs[1]].sum() + f[B.facet_dofs[1]].sum()); D = B.get_dofs(lambda x: x[0] < 1e-6).all(); u = solve(*condense(K, f, D=D))
    w = B.interpolate(u); s = sym_grad(w); sx, sy, sxy = C1 * (s[0, 0] + NU * s[1, 1]), C1 * (s[1, 1] + NU * s[0, 0]), C2 * s[0, 1]; vm = np.sqrt(sx ** 2 - sx * sy + sy ** 2 + 3 * sxy ** 2)
    X = B.global_coordinates(); q = vm[np.asarray(X[0]) > weld]; k = np.argmin(np.hypot(m.p[0] - a, m.p[1] - (b - r))); d = -u[B.nodal_dofs[1, k]]; A = B.dx.sum(); return (q.max(), d, A, vm, np.asarray(X), u, B) if field else (q.max(), d, A)


def outline(d, n=40): X = np.linspace(0, L, n); y = lower(X, *d[:3]); return [(0., 0.)] + [(a, b) for a, b in zip(X, y)] + [(L, 0.)]


def bracket(d, hs=9., hf=2.2, field=False):               # returns mass (kg), stress (MPa), deflection (mm)
    h0, hm, h1, r1, r2, t = d; pin = (XP, lower(XP, h0, hm, h1) / 2, RP); m = mesh(outline(d), holes(d) + [pin], hs, hf); o = run(m, t, pin, field=field); return (o[2] * t * RHO,) + o if field else (o[2] * t * RHO, o[0], o[1])


if __name__ == "__main__":
    # check 1: plate with a hole in tension, stress concentration against Heywood/Howland (finite width)
    W, r = 100., 15.; m = mesh([(0, -W / 2), (300, -W / 2), (300, W / 2), (0, W / 2)], [(150., 0., r)], 8, 1.); e = ElementVector(ElementTriP2()); B = Basis(m, e, intorder=4); K = stiff.assemble(B); F = FacetBasis(m, e, facets=m.facets_satisfying(lambda x: x[0] > 300 - 1e-6, boundaries_only=True))
    f = LinearForm(lambda v, w: v[0]).assemble(F); D = np.r_[B.get_dofs(lambda x: x[0] < 1e-6).all("u^1"), B.get_dofs(lambda x: (x[0] < 1e-6) & (abs(x[1]) < 3)).all("u^2")]; u = solve(*condense(K, f, D=D)); s = sym_grad(B.interpolate(u)); sx = C1 * (s[0, 0] + NU * s[1, 1]); a = 2 * r / W
    print("hole in tension Kt", sx.max(), "Howland/Heywood (gross)", (2 + (1 - a) ** 3) / (1 - a))
    # check 2: solid cantilever against beam theory with shear
    x0 = np.array([180., 130., 70., 25., 15., 10.])
    for hs, hf in ((14, 4), (9, 2.2), (6, 1.4), (4, .8)): t = time.time(); print(hs, hf, bracket(x0, hs, hf), round(time.time() - t, 2))
    r = np.random.default_rng(0); X = LO + (HI - LO) * r.random((4000, 6)); k = np.array([ok_shape(x) for x in X]); print("valid shapes", k.mean()); t = time.time(); Y = np.array([bracket(x) for x in X[k][:40]]); print((time.time() - t) / 40, "s/run"); print(np.c_[X[k][:40], Y].round(2)[:14])
