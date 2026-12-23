"""Free-form 'generative' bracket by topology optimisation (SIMP, density filter), then cut out, meshed and checked like every other design.
Run: python3 topo_V1.py  (about 5 minutes). Same weld line, pin, load and limits as fea.py; the pin sits where the best parametric bracket has it."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np, scipy.sparse as sp, json, time
from scipy.sparse.linalg import splu
from scipy.ndimage import gaussian_filter, zoom, label
from skimage.measure import find_contours, approximate_polygon
import fea
from fea import NU, SMAX, DMAX, RHO, LO, HI, run, mesh
H = 4.; NX, NY = 75, 60; PIN = (270., -39.)                # 300 x 240 mm envelope


def simp(vf, rmin=2.2, p=3., it=90):
    k = np.array([1 / 2 - NU / 6, 1 / 8 + NU / 8, -1 / 4 - NU / 12, -1 / 8 + 3 * NU / 8, -1 / 4 + NU / 12, -1 / 8 - NU / 8, NU / 6, 1 / 8 - 3 * NU / 8])
    KE = 1 / (1 - NU ** 2) * k[np.array([[0, 1, 2, 3, 4, 5, 6, 7], [1, 0, 7, 6, 5, 4, 3, 2], [2, 7, 0, 5, 6, 3, 4, 1], [3, 6, 5, 0, 7, 2, 1, 4], [4, 5, 6, 7, 0, 1, 2, 3], [5, 4, 3, 2, 1, 0, 7, 6], [6, 3, 4, 1, 2, 7, 0, 5], [7, 2, 1, 4, 3, 6, 5, 0]])]
    ey, ex = np.meshgrid(np.arange(NY), np.arange(NX)); ey, ex = ey.ravel(), ex.ravel(); n1 = (NY + 1) * ex + ey; n2 = n1 + NY + 1                      # node 0 at top left, y downwards
    ed = np.column_stack([2 * n1 + 2, 2 * n1 + 3, 2 * n2 + 2, 2 * n2 + 3, 2 * n2, 2 * n2 + 1, 2 * n1, 2 * n1 + 1]); iK = np.kron(ed, np.ones((8, 1), int)).ravel(); jK = np.kron(ed, np.ones((1, 8), int)).ravel(); nd = 2 * (NX + 1) * (NY + 1)
    cx, cy = (ex + .5) * H, -(ey + .5) * H; r = np.hypot(cx - PIN[0], cy - PIN[1]); solid = (r < 23) & (r >= 11); void = r < 11
    X, Y = np.meshgrid(np.arange(NX + 1) * H, -np.arange(NY + 1) * H, indexing="ij"); d = np.hypot(X - PIN[0], Y - PIN[1]).ravel(); lo = np.where((d < 15) & (d > 9) & (Y.ravel() < PIN[1]))[0]; F = np.zeros(nd); F[2 * lo + 1] = 1. / len(lo)
    free = np.setdiff1d(np.arange(nd), np.arange(2 * (NY + 1))); D = np.hypot(ex[:, None] - ex, ey[:, None] - ey) if NX * NY < 6000 else None; W = sp.csr_matrix(np.maximum(0, rmin - D)); Ws = np.asarray(W.sum(1)).ravel()
    x = np.full(NX * NY, vf); hist = []
    for t in range(it):
        xp = np.asarray(W @ x) / Ws; xp[solid] = 1; xp[void] = 0; sK = (KE.ravel()[None] * (1e-9 + xp[:, None] ** p)).ravel(); K = sp.csc_matrix((sK, (iK, jK)), shape=(nd, nd))[free][:, free]; u = np.zeros(nd); u[free] = splu(K).solve(F[free])
        ce = np.einsum("ij,jk,ik->i", u[ed], KE, u[ed]); hist.append(float((xp ** p * ce).sum())); dc = np.asarray(W @ (-p * xp ** (p - 1) * ce / Ws)); dv = np.asarray(W @ (1 / Ws)); a, b = 0, 1e9
        while (b - a) / (a + b) > 1e-4:
            m = (a + b) / 2; z = np.clip(x * np.sqrt(np.maximum(-dc / dv / m, 0)), np.maximum(0, x - .2), np.minimum(1, x + .2)); q = np.asarray(W @ z) / Ws; q[solid] = 1; q[void] = 0
            if q.mean() > vf: a = m
            else: b = m
        x = z
    return xp.reshape(NX, NY), hist


def cutout(rho, lev=.5, smooth=1.2):                      # smooth outline of the material, with small holes and islands removed; corners at the weld kept
    up = 4; g = np.pad(rho, 3, mode="constant"); g[:3] = g[3]; z = gaussian_filter(zoom(g, up, order=1), smooth * up / 2); xs = (np.arange(z.shape[0]) + .5) / up - 3; ys = (np.arange(z.shape[1]) + .5) / up - 3
    lb, n = label(z > lev); keep = lb == np.argmax(np.bincount(lb.ravel())[1:]) + 1; z = np.where(keep | (z <= lev), z, 0); xmm, ymm = xs * H, -ys * H; z[np.hypot(xmm[:, None] - PIN[0], ymm[None] - PIN[1]) < 13] = 1; i0 = np.argmin(abs(xmm)); z = z[i0:]; xmm = xmm[i0:]
    z = np.pad(z, 1); poly = []
    for c in find_contours(z, lev):
        c = approximate_polygon(c, .5)[:-1]; q = np.column_stack([np.interp(c[:, 0] - 1, np.arange(len(xmm)), xmm), np.interp(c[:, 1] - 1, np.arange(len(ymm)), ymm)]); A = .5 * abs(np.dot(q[:, 0], np.roll(q[:, 1], 1)) - np.dot(q[:, 1], np.roll(q[:, 0], 1)))
        if A > 150: poly.append((A, q))
    poly.sort(key=lambda a: -a[0]); o = poly[0][1]; o[:, 0] = np.where(o[:, 0] < 3, 0, o[:, 0]); o[:, 1] = np.minimum(o[:, 1], 0); return o, [q for _, q in poly[1:]]


def meshpoly(o, hol, hs=7., hf=2.2):
    import gmsh; fea.init(); gmsh.clear(); g = gmsh.model.geo; loops = []
    def ring(q): p = [g.addPoint(x, y, 0) for x, y in q]; l = [g.addLine(p[i], p[(i + 1) % len(p)]) for i in range(len(p))]; loops.append(g.addCurveLoop(l)); return l
    fine = ring(o)
    for q in hol: fine += ring(q)
    c = g.addPoint(*PIN, 0); q = [g.addPoint(PIN[0] + 12 * np.cos(a), PIN[1] + 12 * np.sin(a), 0) for a in np.arange(4) * np.pi / 2]; arcs = [g.addCircleArc(q[i], c, q[(i + 1) % 4]) for i in range(4)]; loops.append(g.addCurveLoop(arcs)); g.addPlaneSurface(loops); g.synchronize(); f = gmsh.model.mesh.field
    f.add("Distance", 1); f.setNumbers(1, "CurvesList", fine + arcs); f.add("Threshold", 2)
    for k, v in (("InField", 1), ("SizeMin", hf), ("SizeMax", hs), ("DistMin", 1), ("DistMax", 20)): f.setNumber(2, k, v)
    f.setAsBackgroundMesh(2)
    for k in ("MeshSizeFromPoints", "MeshSizeExtendFromBoundary", "MeshSizeFromCurvature"): gmsh.option.setNumber("Mesh." + k, 0)
    gmsh.model.mesh.generate(2); tag, xy, _ = gmsh.model.mesh.getNodes(); T = gmsh.model.mesh.getElementsByType(2)[1].reshape(-1, 3).astype(int); m = np.zeros(int(tag.max()) + 1, int); m[tag.astype(int)] = np.arange(len(tag)); u, inv = np.unique(m[T], return_inverse=True)
    from skfem import MeshTri; return MeshTri(xy.reshape(-1, 3)[u, :2].T, inv.reshape(T.shape).T)


if __name__ == "__main__":
    out = []
    for vf in (.2, .225, .25, .275, .3, .35, .4, .5):
        t = time.time(); rho, h = simp(vf); o, hol = cutout(rho); r = dict(vf=vf, outline=o.round(2).tolist(), holes=[q.round(2).tolist() for q in hol], compliance=h[-1])
        for nm, hs, hf in (("std", 7., 2.2), ("fine", 4., 1.)):
            s, d, A = run(meshpoly(o, hol, hs, hf), 10., (*PIN, 12.)); tk = max(LO[5], 10 * max(s / SMAX, d / DMAX)); r[nm] = dict(stress10=float(s), defl10=float(d), area=float(A), t=float(tk), mass=float(A * tk * RHO), by="stress" if s / SMAX > d / DMAX else "deflection")
        out.append(r); print(vf, len(o), len(hol), r["std"], r["fine"], round(time.time() - t, 1), flush=True)
    json.dump(out, open("topo_V1.json", "w"))
