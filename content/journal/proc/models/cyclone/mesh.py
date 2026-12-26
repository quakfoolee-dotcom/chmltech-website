"""Block-structured (O-grid) mesh of the Stairmand high-efficiency cyclone, D = 0.29 m, written directly as an OpenFOAM polyMesh.
z = 0 is the cone tip (diameter 0.375D). Dust bin -D to 0 (diameter D), cone 0 to 2.5D, cylinder 2.5D to 4D, vortex finder (diameter 0.5D, thin wall)
from 3.5D to the roof at 4D and on up to 5.5D. The inlet duct (0.5D high, 0.2D wide) runs from x = -0.85D to its opening in the cylinder wall, the 53.13 degree
arc with y between 0.3D and 0.5D. With duct=False the duct is left out and the opening itself is the inlet patch: a shortcut that gives far too little swirl."""
import os, sys
import numpy as np
D = 0.29; R = D / 2; RE = 0.25 * D; RB = 0.1875 * D; Z = dict(bin=-D, tip=0., cone=2.5 * D, lip=3.5 * D, roof=4 * D, top=5.5 * D); TH0, TH1 = np.pi / 2, np.pi - np.arcsin(.6)
def graded(n, g):       # n cells from 0 to 1, last/first cell size ratio g
    q = g ** (1 / max(n - 1, 1)); s = q ** np.arange(n); return np.r_[0, np.cumsum(s) / s.sum()]
def template(f, duct=True):
    N = 4 * int(round(16 * f)); Ni = int(round(N * 53.13 / 360 * .98)); n = N // 4
    th = np.r_[TH0 + (TH1 - TH0) * np.arange(Ni) / Ni, TH1 + (2 * np.pi - (TH1 - TH0)) * np.arange(N - Ni) / (N - Ni)]   # th[0..Ni] is the inlet arc
    if duct:      # wider first cells on the arc, where the duct wall is tangent to the cylinder and the cells are most skewed
        w_ = np.interp((np.arange(Ni) + .5) / Ni, [0, .1, .4, 1], [1.7, 1.45, 1., .9]); th[:Ni] = TH0 + (TH1 - TH0) * np.r_[0, np.cumsum(w_)[:-1]] / w_.sum()
    ph = 2 * np.pi * np.arange(N) / N + np.pi / 4; a = .085 * D; rb = a * (.55 / np.maximum(abs(np.cos(ph)), abs(np.sin(ph))) + .45); B = np.c_[rb * np.cos(th), rb * np.sin(th)]
    s0, s1, s2, s3 = B[0:n + 1], B[n:2 * n + 1], B[2 * n:3 * n + 1], np.vstack([B[3 * n:], B[:1]]); u = np.linspace(0, 1, n + 1); core = np.zeros((n + 1, n + 1, 2))
    lo, hi, le, ri = s0, s2[::-1], s3[::-1], s1                      # lo: v=0, ri: u=1, hi: v=1, le: u=0
    for i in range(n + 1):
        for j in range(n + 1):
            U, V = u[i], u[j]; core[i, j] = (1 - V) * lo[i] + V * hi[i] + (1 - U) * le[j] + U * ri[j] - ((1 - U) * (1 - V) * lo[0] + U * (1 - V) * lo[n] + (1 - U) * V * hi[0] + U * V * hi[n])
    na, nb = int(round(8 * f)), int(round(11 * f)); ta = graded(na, 1.0); tb = graded(nb, .28); circ = np.c_[np.cos(th), np.sin(th)]
    P = [core.reshape(-1, 2)]; idc = np.arange((n + 1) ** 2).reshape(n + 1, n + 1); ring0 = np.r_[idc[:n, 0], idc[n, :n], idc[n:0:-1, n], idc[0, n:0:-1]]; rings = [ring0]; k = (n + 1) ** 2
    for t in ta[1:]: P.append((1 - t) * B + t * RE * circ); rings.append(np.arange(k, k + N)); k += N
    for t in tb[1:]: P.append((RE + t * (R - RE)) * circ); rings.append(np.arange(k, k + N)); k += N
    P = np.vstack(P); q = [[idc[i, j], idc[i + 1, j], idc[i + 1, j + 1], idc[i, j + 1]] for i in range(n) for j in range(n)]; zone = [0] * len(q); jx = np.r_[1:N, 0]
    for r in range(len(rings) - 1):
        a_, b_ = rings[r], rings[r + 1]; q += np.c_[a_, b_, b_[jx], a_[jx]].tolist(); zone += [0 if r < na else 1] * N
    return P, np.array(q), np.array(zone), rings, na, N, Ni, circ
def build(case, f=1., duct=True):
    P, Q, zone, rings, na, N, Ni, circ = template(f, duct); nP = len(P); dz = lambda L, h: max(1, int(round(L / (h / f)))); h = .0135
    zb = Z["bin"] * (1 - graded(dz(D, 2 * h), .35)); zs = [zb]                                             # bin: finer toward the tip
    for a, b, hh in ((Z["tip"], Z["cone"], h), (Z["cone"], Z["lip"], h), (Z["lip"], Z["roof"], h * .85), (Z["roof"], Z["top"], 1.6 * h)): zs.append(np.linspace(a, b, dz(b - a, hh) + 1)[1:])
    z = np.concatenate(zs); nz = len(z); sc = np.where(z <= 0, RB / R, np.where(z < Z["cone"], (RB + (R - RB) * z / Z["cone"]) / R, 1.)); pts = np.concatenate([np.c_[P * s, np.full(nP, zz)] for s, zz in zip(sc, z)]); tot = len(pts); cells = []
    # duplicate points on the vortex finder wall, lip excluded, up to the roof
    ringE = rings[na]; dup = {}; extra = []
    for k in range(nz):
        if Z["lip"] + 1e-6 < z[k] < Z["roof"] + 1e-6:
            for p in ringE: dup[(k, p)] = tot + len(extra); extra.append([*(P[p] * sc[k]), z[k]])
    if extra: pts = np.vstack([pts, extra]); tot = len(pts)
    ltag = []
    for k in range(nz - 1):
        zm = .5 * (z[k] + z[k + 1]); sel = np.ones(len(Q), bool) if zm < Z["roof"] else zone == 0; q = Q[sel]; lo, hi = q + k * nP, q + (k + 1) * nP
        if Z["lip"] < zm < Z["roof"]:
            m = zone[sel] == 1; mp0 = np.arange(nP); mp0 = mp0 + k * nP; mp1 = np.arange(nP) + (k + 1) * nP
            for p in ringE: mp0[p] = dup.get((k, p), mp0[p]); mp1[p] = dup.get((k + 1, p), mp1[p])
            lo[m] = mp0[q[m]]; hi[m] = mp1[q[m]]
        cells.append(np.c_[lo, hi])
    # outer ring of the dust bin, radius RB to R
    nbx = int(round(7 * f)); rr = RB + (R - RB) * graded(nbx, .6); kb = [k for k in range(nz) if z[k] < 1e-9]; oid = {}; add = []
    for k in kb:
        for r in range(1, nbx + 1):
            for j in range(N): oid[(k, r, j)] = tot + len(add); add.append([rr[r] * circ[j, 0], rr[r] * circ[j, 1], z[k]])
    pts = np.vstack([pts, add]); g = lambda k, r, j: oid[(k, r, j % N)] if r else rings[-1][j % N] + k * nP
    cells.append(np.array([[g(k, r, j), g(k, r + 1, j), g(k, r + 1, j + 1), g(k, r, j + 1), g(k + 1, r, j), g(k + 1, r + 1, j), g(k + 1, r + 1, j + 1), g(k + 1, r, j + 1)] for k in kb[:-1] for r in range(nbx) for j in range(N)]))
    if duct:
        nx = int(round(16 * f)); s = graded(nx, 2.); ks = [k for k in range(nz) if z[k] > Z["lip"] - 1e-6 and z[k] < Z["roof"] + 1e-6]; base = len(pts); did = {}; add = []
        for k in ks:
            for i in range(1, nx + 1):
                for j in range(Ni + 1): x0, y0 = R * circ[j % N]; did[(k, i, j)] = base + len(add); add.append([x0 * (1 - s[i]) - .85 * D * s[i], y0, z[k]])
        pts = np.vstack([pts, add]); g2 = lambda k, i, j: did[(k, i, j)] if i else rings[-1][j] + k * nP
        cells.append(np.array([[g2(k, i, j), g2(k, i + 1, j), g2(k, i + 1, j + 1), g2(k, i, j + 1), g2(k + 1, i, j), g2(k + 1, i + 1, j), g2(k + 1, i + 1, j + 1), g2(k + 1, i, j + 1)] for k in ks[:-1] for i in range(nx) for j in range(Ni)]))
    write(case, pts, np.vstack(cells), duct); return len(np.vstack(cells))
def write(case, pts, H, duct=True):
    used = np.unique(H); mp = np.full(len(pts), -1); mp[used] = np.arange(len(used)); pts = pts[used]; H = mp[H]; nC = len(H)
    v = pts[H]; vol = np.einsum("ij,ij->i", np.cross(v[:, 1] - v[:, 0], v[:, 3] - v[:, 0]), v[:, 4] - v[:, 0]); assert (vol > 0).all(), (vol <= 0).sum()
    # number the cells along the axis within columns so that the matrix bandwidth stays small
    fs = np.array([[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]); F = H[:, fs].reshape(-1, 4); own = np.repeat(np.arange(nC), 6); key = np.sort(F, 1); o = np.lexsort(key.T[::-1]); k = key[o]; same = (k[1:] == k[:-1]).all(1)
    i = np.where(same)[0]; a, b = o[i], o[i + 1]; sw = own[a] > own[b]; a2, b2 = np.where(sw, b, a), np.where(sw, a, b); io = np.lexsort((own[b2], own[a2])); IF, IO, IN = F[a2[io]], own[a2[io]], own[b2[io]]
    is_b = np.ones(len(F), bool); is_b[a] = is_b[b] = False; bf = np.where(is_b)[0]; c = pts[F[bf]].mean(1); r = np.hypot(c[:, 0], c[:, 1]); pat = np.full(len(bf), 2); pat[c[:, 2] > Z["top"] - 1e-6] = 1
    P4 = pts[F[bf]]; zlo = P4[..., 2].min(1); zhi = P4[..., 2].max(1)
    if duct: pat[c[:, 0] < -.85 * D + 1e-6] = 0
    else: pat[(zlo > Z["lip"] - 1e-6) & (zhi < Z["roof"] + 1e-6) & (zhi - zlo > 1e-6) & (r > .9 * R) & (c[:, 0] < 0) & (c[:, 1] > .3 * D - 1e-6)] = 0
    pat[(pat == 2) & (abs(r - RE) < .02 * RE) & (zhi - zlo > 1e-6) & (zlo > Z["lip"] - 1e-6)] = 3
    d = f"{case}/constant/polyMesh"; os.makedirs(d, exist_ok=True); bo = np.lexsort((own[bf], pat)); BF, BO = F[bf[bo]], own[bf[bo]]; cnt = np.bincount(pat, minlength=4); nI = len(IF)
    hd = lambda cl, ob, note="": f"FoamFile {{ version 2.0; format ascii; class {cl}; {note} location \"constant/polyMesh\"; object {ob}; }}\n"
    open(f"{d}/points", "w").write(hd("vectorField", "points") + f"{len(pts)}\n(\n" + "\n".join("(%.9g %.9g %.9g)" % tuple(p) for p in pts) + "\n)\n"); A = np.vstack([IF, BF])
    open(f"{d}/faces", "w").write(hd("faceList", "faces") + f"{len(A)}\n(\n" + "\n".join("4(%d %d %d %d)" % tuple(p) for p in A) + "\n)\n"); note = f"note \"nPoints:{len(pts)} nCells:{nC} nFaces:{len(A)} nInternalFaces:{nI}\";"
    for n, x in (("owner", np.r_[IO, BO]), ("neighbour", IN)): open(f"{d}/{n}", "w").write(hd("labelList", n, note) + f"{len(x)}\n(\n" + "\n".join(map(str, x)) + "\n)\n")
    s = nI; t = "4\n(\n"
    for nm, ty, q in zip(("inlet", "outlet", "walls", "finder"), ("patch", "patch", "wall", "wall"), cnt): t += f"{nm} {{ type {ty}; nFaces {q}; startFace {s}; }}\n"; s += q
    open(f"{d}/boundary", "w").write(hd("polyBoundaryMesh", "boundary") + t + ")\n"); print(dict(cells=nC, patches=cnt.tolist()))
if __name__ == "__main__": build(sys.argv[1], float(sys.argv[2]))
