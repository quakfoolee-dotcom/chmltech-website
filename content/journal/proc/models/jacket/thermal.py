"""Periodic fully developed heat transfer on a frozen RANS flow (Chmltech Online Journal, Vol. 106, Issue 26).

Why this exists: in the OpenFOAM v1912 build used, the Boussinesq solver diverges on wall-resolved meshes (its pressure
gradient is reconstructed from face fluxes, which fails on cells this thin) and function objects (scalarTransport)
crash, so the temperature is solved here, on the velocity and eddy viscosity from simpleFoam.

Method (Patankar, Liu and Sparrow 1977): with the heated walls held at a constant temperature, the temperature far from
the inlet decays along the channel as theta(x, y, z) = phi(x, y, z) exp(-lambda z), with phi periodic over one period
of the geometry. Substituting into the finite-volume energy balance of each cell,
    sum_f |F_f,in| (phi_P - phi_N e^(-lambda dz)) + sum_f D_f (phi_P - phi_N e^(-lambda dz)) + sum_w D_w phi_P = 0,
where F are the face volume fluxes from simpleFoam (upwind), D_f = Gamma_f |S_f| / |d . n| the diffusion conductance
with Gamma = nu/Pr + nu_t/Pr_t, D_w the conductance to a heated wall (theta = 0) and dz the axial distance between the
two cell centres (shifted by the period across the inlet/outlet pair). lambda * dz is below 1e-3 here, so
e^(-lambda dz) = 1 - lambda dz is exact to 1e-7, and the balance becomes the generalized eigenproblem
    A0 phi = lambda (-B) phi,
whose smallest eigenvalue lambda is the decay rate of the bulk temperature. The heat transfer coefficient follows from
the energy balance of the water: h = rho cp Q lambda / P_heated (Q the flow through the section, P_heated the heated
perimeter). Inverse iteration on a sparse LU factorization of A0 finds lambda.
"""
import json, math, os, re, sys
import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import foamio as F


def read_surface(case, time, name, mesh):
    """surfaceScalarField: internal values (nint,) and boundary values {patch: (nFaces,)}."""
    path = os.path.join(case, str(time), name)
    s = F._body(path)
    m = re.search(r"internalField\s+(uniform|nonuniform)", s)
    bf = s.index("boundaryField", m.start())
    txt = s[m.start(1):bf].rsplit(";", 1)[0].strip()
    if txt.startswith("uniform"):
        internal = np.full(mesh.nint, float(F._NUM.findall(txt[7:])[0]))
    else:
        k, a = F._list_start(txt); b = txt.rindex(")")
        internal = np.array(F._NUM.findall(txt[a:b]), float)[:k]
    bvals = {}
    for pname, b in mesh.boundary.items():
        j = re.search(r"\n\s*" + re.escape(pname) + r"\s*\{", s[bf:])
        if not j: continue
        st = bf + j.end(); depth = 1; q = st
        while depth:
            if s[q] == "{": depth += 1
            elif s[q] == "}": depth -= 1
            q += 1
        blk = s[st:q - 1]
        mv = re.search(r"\bvalue\s+(uniform[^;]*|nonuniform[^;]*);", blk, flags=re.S)
        if not mv:
            bvals[pname] = np.zeros(b["nFaces"]); continue
        t = mv.group(1).strip()
        if t.startswith("uniform"): bvals[pname] = np.full(b["nFaces"], float(F._NUM.findall(t[7:])[0]))
        else:
            k, a = F._list_start(t); bb = t.rindex(")")
            bvals[pname] = np.array(F._NUM.findall(t[a:bb]), float)[:k]
    return internal, bvals


def match_faces(mesh, pa, pb, axis_drop):
    """Pair the faces of patches pa and pb that coincide after a translation along `axis_drop` (nearest face centre)."""
    from scipy.spatial import cKDTree
    fa, fb = mesh.patch(pa), mesh.patch(pb)
    keep = [i for i in range(3) if i != axis_drop]
    dist, j = cKDTree(mesh.Cf[fb][:, keep]).query(mesh.Cf[fa][:, keep])
    if len(fa) != len(fb) or len(set(j)) != len(fa) or dist.max() > 1e-6 * max(1.0, np.ptp(mesh.Cf[fa][:, keep])):
        raise SystemExit(f"faces of {pa} and {pb} do not match")
    return fa, fb[j]


DIRECT_MAX = 60000        # cells; above this the eigenproblem's linear solves are iterative


def solve(case, time, nu, pr, prt, heated, period_axis=2, cyclic_pairs=(), u_override=None, nut_override=None,
          tol=1e-10, maxit=200, nonorth=True):
    """Returns dict(lambda, h_per_rhocp=Q*lambda/P, ...) for the periodic fully developed temperature field."""
    mesh = F.Mesh(case)
    if u_override is None:
        phi_i, phi_b = read_surface(case, time, "phi", mesh)
        nut, _ = F.read_field(case, time, "nut", mesh)
    else:                                    # synthetic flow (validation): face flux from an analytic axial velocity
        u_c = u_override(mesh.Cf)
        phi_all = u_c * mesh.Sf[:, period_axis]
        phi_i = phi_all[:mesh.nint]
        phi_b = {p: phi_all[mesh.patch(p)] for p in mesh.boundary}
        nut = np.zeros(mesh.ncells) if nut_override is None else nut_override
    n = mesh.ncells
    gam = nu / pr + np.maximum(nut, 0) / prt
    z = mesh.C[:, period_axis]
    rows, cols, a0, bb = [], [], [], []
    diag = np.zeros(n)

    def couple(P, N, Fin, D, dz):
        """Cell P receives from neighbour N: inflow flux Fin (>= 0), diffusion conductance D, axial offset dz=zN-zP."""
        c = Fin + D
        np.add.at(diag, P, c)
        rows.append(P); cols.append(N); a0.append(-c); bb.append(c * dz)

    # internal faces
    o, nb = mesh.owner[:mesh.nint], mesh.neigh
    d = mesh.C[nb] - mesh.C[o]
    nhat = mesh.Sf[:mesh.nint] / mesh.magSf[:mesh.nint, None]
    dn = np.abs(np.einsum("ij,ij->i", d, nhat))
    w = np.linalg.norm(mesh.Cf[:mesh.nint] - mesh.C[nb], axis=1) / (np.linalg.norm(mesh.Cf[:mesh.nint] - mesh.C[o], axis=1) + np.linalg.norm(mesh.Cf[:mesh.nint] - mesh.C[nb], axis=1))
    gf = w * gam[o] + (1 - w) * gam[nb]
    D = gf * mesh.magSf[:mesh.nint] / dn
    Fo = phi_i                                  # flux owner -> neighbour
    couple(o, nb, np.maximum(-Fo, 0), D, z[nb] - z[o])     # owner receives when Fo < 0
    couple(nb, o, np.maximum(Fo, 0), D, z[o] - z[nb])
    # periodic inlet/outlet pair
    fi, fo = match_faces(mesh, "inlet", "outlet", period_axis)
    Lp = float(np.mean(mesh.Cf[fo, period_axis] - mesh.Cf[fi, period_axis]))
    Pi, Po = mesh.owner[fi], mesh.owner[fo]
    ii = fi - mesh.boundary["inlet"]["startFace"]; oo = fo - mesh.boundary["outlet"]["startFace"]
    Fpair = 0.5 * (phi_b["outlet"][oo] - phi_b["inlet"][ii])   # flow from the outlet cell into the (shifted) inlet cell
    shift = np.zeros(3); shift[period_axis] = Lp
    dvec = (mesh.C[Pi] + shift) - mesh.C[Po]
    dn_p = np.abs(np.einsum("ij,ij->i", dvec, mesh.Sf[fo] / mesh.magSf[fo, None]))
    Dp = 0.5 * (gam[Pi] + gam[Po]) * mesh.magSf[fo] / dn_p
    dz_po = (z[Pi] + Lp) - z[Po]                # neighbour of the outlet cell is the inlet cell one period downstream
    couple(Pi, Po, np.maximum(Fpair, 0), Dp, -dz_po)      # inlet cell receives from the outlet cell (one period upstream)
    couple(Po, Pi, np.maximum(-Fpair, 0), Dp, dz_po)
    # cyclic pairs (spanwise, translation without axial offset)
    for pa, pb, ax in cyclic_pairs:
        fa, fb = mesh.patch(pa), mesh.patch(pb)      # OpenFOAM orders cyclic faces so that face i matches face i
        Pa, Pb = mesh.owner[fa], mesh.owner[fb]
        sh = mesh.Cf[fb] - mesh.Cf[fa]
        dvec = (mesh.C[Pb] - sh) - mesh.C[Pa]
        dnc = np.abs(np.einsum("ij,ij->i", dvec, mesh.Sf[fa] / mesh.magSf[fa, None]))
        Dc = 0.5 * (gam[Pa] + gam[Pb]) * mesh.magSf[fa] / dnc
        ia = fa - mesh.boundary[pa]["startFace"]; ib = fb - mesh.boundary[pb]["startFace"]
        Fc = 0.5 * (phi_b[pa][ia] - phi_b[pb][ib])   # out of side a into side b
        dzc = z[Pb] - z[Pa]
        couple(Pa, Pb, np.maximum(-Fc, 0), Dc, dzc)
        couple(Pb, Pa, np.maximum(Fc, 0), Dc, -dzc)
    # heated walls: theta = 0, molecular conductance to the face
    wall_info = {}
    for p in heated:
        fw = mesh.patch(p); Pw = mesh.owner[fw]
        dw = np.abs(np.einsum("ij,ij->i", mesh.Cf[fw] - mesh.C[Pw], mesh.Sf[fw] / mesh.magSf[fw, None]))
        Dw = (nu / pr) * mesh.magSf[fw] / dw
        np.add.at(diag, Pw, Dw)
        wall_info[p] = (fw, Pw, Dw, dw)
    R = np.concatenate([np.arange(n)] + [np.atleast_1d(r) for r in rows])
    # ---- non-orthogonal correction (linear in phi, so it goes into A0 exactly) -------------------------------------
    # Gauss gradient: grad phi_P = (1/V) sum_f phi_f S_f, with phi_f linear between cells, 0 on heated walls and phi_P on
    # every other boundary (zero gradient); periodic and cyclic faces use the mean of the two cells.
    gr, gc, gv = [[], [], []], [[], [], []], [[], [], []]
    Vabs = np.abs(mesh.V)

    def gadd(P, N, wP, Sf):
        for k in range(3):
            gr[k] += [P, P]; gc[k] += [P, N]; gv[k] += [wP * Sf[:, k] / Vabs[P], (1 - wP) * Sf[:, k] / Vabs[P]]
    Sint = mesh.Sf[:mesh.nint]
    gadd(o, nb, w, Sint); gadd(nb, o, 1 - w, -Sint)
    gadd(Pi, Po, np.full(len(fi), 0.5), mesh.Sf[fi]); gadd(Po, Pi, np.full(len(fo), 0.5), mesh.Sf[fo])
    for pa, pb, ax in cyclic_pairs:
        fa, fb = mesh.patch(pa), mesh.patch(pb); Pa, Pb = mesh.owner[fa], mesh.owner[fb]
        gadd(Pa, Pb, np.full(len(fa), 0.5), mesh.Sf[fa]); gadd(Pb, Pa, np.full(len(fb), 0.5), mesh.Sf[fb])
    cyc = {p for pr_ in cyclic_pairs for p in pr_[:2]}
    for pname in mesh.boundary:
        if pname in heated or pname in cyc or pname in ("inlet", "outlet"): continue
        fz = mesh.patch(pname); Pz = mesh.owner[fz]
        for k in range(3):
            gr[k].append(Pz); gc[k].append(Pz); gv[k].append(mesh.Sf[fz, k] / Vabs[Pz])
    G = [sps.csr_matrix((np.concatenate(gv[k]), (np.concatenate(gr[k]), np.concatenate(gc[k]))), shape=(n, n)) for k in range(3)]
    corr_rows, corr_cols, corr_vals = [], [], []

    def ncorr(P, N, wP, Sf, dvec, gface):
        """Explicit part of the face flux, Gamma (S - Delta) . grad(phi)_f, as matrix rows: out of P, into N."""
        dS = np.einsum("ij,ij->i", dvec, Sf)
        kv = Sf - (np.einsum("ij,ij->i", Sf, Sf) / dS)[:, None] * dvec
        M = None
        for k in range(3):
            sel = sps.csr_matrix((wP, (np.arange(len(P)), P)), shape=(len(P), n)) + sps.csr_matrix((1 - wP, (np.arange(len(P)), N)), shape=(len(P), n))
            term = sps.diags(gface * kv[:, k]) @ (sel @ G[k])
            M = term if M is None else M + term
        return M
    Mi = ncorr(o, nb, w, Sint, d, gf)
    So = sps.csr_matrix((np.ones(mesh.nint), (o, np.arange(mesh.nint))), shape=(n, mesh.nint))
    Sn = sps.csr_matrix((np.ones(mesh.nint), (nb, np.arange(mesh.nint))), shape=(n, mesh.nint))
    Acorr = -(So @ Mi) + (Sn @ Mi)
    for p, (fw, Pw, Dw, dw) in wall_info.items():          # heated walls: d from the cell centre to the face
        dvw = mesh.Cf[fw] - mesh.C[Pw]
        Mw = ncorr(Pw, Pw, np.ones(len(fw)), mesh.Sf[fw], dvw, np.full(len(fw), nu / pr))
        Swn = sps.csr_matrix((np.ones(len(fw)), (Pw, np.arange(len(fw)))), shape=(n, len(fw)))
        Acorr = Acorr - (Swn @ Mw)                          # outflow to the wall = D phi_P - Gamma k.grad(phi)_P (S outward)

    Cc = np.concatenate([np.arange(n)] + [np.atleast_1d(c) for c in cols])
    A0 = sps.csc_matrix((np.concatenate([diag] + [np.atleast_1d(v) for v in a0]), (R, Cc)), shape=(n, n))
    if nonorth: A0 = sps.csc_matrix(A0 + Acorr)
    Bm = sps.csc_matrix((np.concatenate([np.zeros(n)] + [np.atleast_1d(v) for v in bb]), (R, Cc)), shape=(n, n))
    layers = len(np.unique(np.round(z / max(Lp, 1e-12), 6)))
    if n <= DIRECT_MAX or layers <= 8:                      # sparse LU: exact; its fill-in grows fast only in 3D meshes
        lu = spla.splu(A0)
        lin = lambda b, x0: lu.solve(b)
    else:                                                   # large 3D meshes: ILU-preconditioned GMRES to 1e-12
        ilu = spla.spilu(A0, drop_tol=1e-6, fill_factor=12)
        Mp = spla.LinearOperator((n, n), ilu.solve)
        def lin(b, x0):
            y, info = spla.gmres(A0, b, x0=x0, M=Mp, rtol=1e-12, atol=0.0, restart=60, maxiter=400)
            if info: raise RuntimeError(f"GMRES did not converge (info {info})")
            return y
    x = np.ones(n); lam_old = None; it = 0; y = None
    for it in range(1, maxit + 1):
        y = lin(-(Bm @ x), None if y is None else x * np.linalg.norm(y))
        mu = float(np.dot(y, x) / np.dot(x, x))
        x = y / np.linalg.norm(y)
        lam = 1 / mu
        if lam_old is not None and abs(lam - lam_old) < tol * abs(lam): break
        lam_old = lam
    if np.median(x) < 0: x = -x
    resid = float(np.linalg.norm(A0 @ x + lam * (Bm @ x)) / np.linalg.norm(A0 @ x))
    # bulk temperature and wall heat flux on the outlet section, for local coefficients
    Fout = phi_b["outlet"]; Pout = mesh.owner[mesh.patch("outlet")]
    Q = float(Fout.sum())
    th_b = float((Fout * x[Pout]).sum() / Q)
    heated_area = sum(mesh.magSf[wi[0]].sum() for wi in wall_info.values())
    perim = heated_area / Lp
    q_wall = {p: (wi[2] * x[wi[1]]) / mesh.magSf[wi[0]] for p, wi in wall_info.items()}   # rho cp theta-flux per area
    vol_b = float((x * np.abs(mesh.V)).sum() / np.abs(mesh.V).sum())
    return dict(lam=lam, Q=Q, perimeter=perim, period=Lp, h_over_rhocp=Q * lam / perim, iterations=it, residual=resid,
                theta=x, theta_bulk_outlet=th_b, q_wall=q_wall, wall_info=wall_info, mesh=mesh, ncells=n)


if __name__ == "__main__":
    print(json.dumps({k: v for k, v in solve(sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), 0.85,
                                             sys.argv[5].split(",")).items() if isinstance(v, (int, float))}, indent=1))
