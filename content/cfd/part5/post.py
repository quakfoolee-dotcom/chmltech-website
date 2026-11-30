"""CFD series Part 5: post-processing. Reads the OpenFOAM runs in content/cfd/part5/run/, computes every number the article
quotes, and writes content/cfd/part5/results.json plus the browser data in assets/data/cfd/part5/.

Usage:  python3 -I content/cfd/part5/post.py        (needs numpy, scipy, meshio)
"""
import glob, json, math, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cases as C
import bend as B
import meshio
from scipy.interpolate import griddata

ROOT = C.ROOT
OUT = os.path.join(ROOT, "assets", "data", "cfd", "part5")
RHO, D, R, NU, EPS = C.RHO, C.D, C.R, C.NU, C.EPS
from sizing_line_article import R15                                 # Part 5 of the sizing series (Swamee-Jain)
from sizing_articles import CP                                       # kJ/kg.K


# ---------------------------------------------------------------- hand calculations
def colebrook(re, eps=EPS, d=D):
    f = 0.02
    for _ in range(200):
        f = (-2 * math.log10(eps / (3.7 * d) + 2.51 / (re * math.sqrt(f)))) ** -2
    return f


def swamee(re, eps=EPS, d=D):
    return 0.25 / (math.log10(eps / (3.7 * d) + 5.74 / re ** 0.9)) ** 2


def ks_for_f(f_target, re):
    """Roughness that makes Colebrook give f_target (bisection, metres)."""
    lo, hi = 1e-9, 1e-3
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if colebrook(re, mid) < f_target: lo = mid
        else: hi = mid
    return math.sqrt(lo * hi)


def kpa100(f, v):           # pressure drop per 100 m, kPa, Darcy-Weisbach
    return f * 100 / D * RHO * v * v / 2 / 1000


# ---------------------------------------------------------------- reading runs
def log_series(case):
    txt = open(os.path.join(C.RUN, case, "log.simpleFoam")).read()
    it, res = [], {"p": [], "Ux": [], "k": [], "epsilon": [], "omega": []}
    grad = []
    for blk in txt.split("\nTime = ")[1:]:
        n = int(blk.split("\n", 1)[0].strip()); it.append(n)
        for fld in res:
            m = re.search(r"Solving for %s, Initial residual = ([0-9.eE+-]+)" % fld, blk)
            res[fld].append(float(m.group(1)) if m else None)
        m = re.findall(r"pressure gradient = ([0-9.eE+-]+)", blk)
        grad.append(float(m[-1]) if m else None)
    conv = re.search(r"SIMPLE solution converged in (\d+) iterations", txt)
    return dict(it=it, res={k: v for k, v in res.items() if any(x is not None for x in v)}, grad=grad,
                converged=int(conv.group(1)) if conv else None, clock=float(re.findall(r"ClockTime = ([0-9.]+)", txt)[-1]))


def solve_check(case):
    """Zero-iteration solves (v1912 skips a field once its residual is below the solver tolerance). For each field: how many
    steps were skipped, the first skipped step and its residual, and, for the straight runs, how far the monitored pressure
    gradient moved between that step and the end. A field counts as frozen if it was skipped before the monitor had settled
    to 0.01% or while its residual was above 1e-10."""
    import gzip
    fn = os.path.join(C.RUN, case, "log.simpleFoam")
    txt = open(fn).read() if os.path.exists(fn) else gzip.open(fn + ".gz", "rt").read()
    steps = txt.split("\nTime = ")[1:]
    its = [int(b.split("\n", 1)[0]) for b in steps]
    grad = []
    for blk in steps:
        m = re.findall(r"pressure gradient = ([0-9.eE+-]+)", blk); grad.append(float(m[-1]) if m else None)
    settle = None
    if grad[-1]:
        settle = its[next(i for i in range(len(grad)) if all(abs(x / grad[-1] - 1) < 1e-4 for x in grad[i:]))]
    out = {"steps": len(steps), "monitor_settled_at": settle, "fields": {}, "frozen": []}
    for fld in ("Ux", "Uy", "Uz", "k", "epsilon", "omega", "p"):
        n, zero = 0, []
        for i, blk in enumerate(steps):
            m = re.findall(r"Solving for %s, Initial residual = ([0-9.eE+-]+), Final residual = [0-9.eE+-]+, No Iterations (\d+)" % fld, blk)
            if not m: continue
            n += 1
            if any(int(x[1]) == 0 for x in m): zero.append((its[i], float(m[0][0]), i))
        if not n: continue
        d = {"solved_steps": n, "zero_iteration_steps": len(zero)}
        if zero:
            it0, r0, i0 = zero[0]
            d.update(first_zero_at=it0, residual_at_first_zero=r0, max_residual_when_skipped=max(z[1] for z in zero))
            if grad[-1] and grad[i0]: d["monitor_change_after_first_zero_pct"] = abs(grad[-1] / grad[i0] - 1) * 100
            if (settle is not None and it0 < settle) or d["max_residual_when_skipped"] > 1e-10: out["frozen"].append(fld)
        out["fields"][fld] = d
    return out


def vtk(case, time=None):
    fs = sorted(glob.glob(os.path.join(C.RUN, case, "VTK", f"{case}_*.vtk")), key=lambda p: int(re.findall(r"_(\d+)\.vtk$", p)[0]))
    if time is not None: fs = [p for p in fs if p.endswith(f"_{time}.vtk")]
    m = meshio.read(fs[-1])
    cents, vols, data, rads = [], [], {}, []
    for blk_i, blk in enumerate(m.cells):
        pts = m.points[blk.data]                              # (n, npts, 3)
        cents.append(pts.mean(axis=1))
        rads.append(np.hypot(pts[:, :, 1], pts[:, :, 2]).mean(axis=1))
        vols.append(cell_volume(pts, blk.type))
        for k, v in m.cell_data.items():
            data.setdefault(k, []).append(np.asarray(v[blk_i]))
    vtk.rad = np.concatenate(rads)
    return np.vstack(cents), np.concatenate(vols), {k: np.concatenate(v) if np.asarray(v[0]).ndim == 1 else np.vstack(v) for k, v in data.items()}


def phi_sum(case, patch):
    """Volume flow through a boundary patch (m3/s): the sum of the solver's own face fluxes phi on that patch."""
    t = max(int(d) for d in os.listdir(os.path.join(C.RUN, case)) if d.isdigit())
    s = open(os.path.join(C.RUN, case, str(t), "phi")).read()
    blk = s[s.index("boundaryField"):]
    blk = blk[re.search(r"\b%s\s*\{" % patch, blk).end():]
    m = re.search(r"value\s+nonuniform\s+List<scalar>\s*(\d+)\s*\((.*?)\)", blk, flags=re.S)
    return float(np.array(m.group(2).split(), float).sum())


def patch_flux(case, patch):
    """Volume flow through a boundary patch from its VTK file (m3/s): sum of U . A over the faces."""
    f = sorted(glob.glob(os.path.join(C.RUN, case, "VTK", patch, f"{patch}_*.vtk")), key=lambda p: int(re.findall(r"_(\d+)\.vtk$", p)[0]))[-1]
    m = meshio.read(f); tot = 0.0
    for i, blk in enumerate(m.cells):
        P = m.points[blk.data]; Uf = np.asarray(m.cell_data["U"][i])
        A = np.zeros((len(P), 3))
        for k in range(1, P.shape[1] - 1):
            A += np.cross(P[:, k] - P[:, 0], P[:, k + 1] - P[:, 0]) / 2
        tot += float(np.einsum("ij,ij->i", Uf, A).sum())
    return tot


def tet_vol(a, b, c, d):
    return np.abs(np.einsum("ij,ij->i", np.cross(b - a, c - a), d - a)) / 6


def cell_volume(p, kind):
    if kind == "hexahedron":   # VTK order 0-3 bottom, 4-7 top; 6 tets around the 0-6 diagonal
        t = [(0, 1, 2, 6), (0, 2, 3, 6), (0, 3, 7, 6), (0, 7, 4, 6), (0, 4, 5, 6), (0, 5, 1, 6)]
    elif kind == "wedge":      # VTK wedge: 0-2 one triangle, 3-5 the other
        t = [(0, 1, 2, 3), (1, 2, 3, 4), (2, 3, 4, 5)]
    else:
        raise ValueError(kind)
    return sum(tet_vol(p[:, a], p[:, b], p[:, c], p[:, d]) for a, b, c, d in t)


# ---------------------------------------------------------------- straight pipes
def straight_case(name, hand_f, mu_eff=None):
    meta = json.load(open(os.path.join(C.RUN, name, "meta.json")))
    L = log_series(name)
    G = L["grad"][-1]                                          # kinematic pressure gradient, m/s2
    U = meta["U"]; nu = meta["nu"]
    re = U * D / nu
    f = 2 * G * D / U ** 2
    utau = math.sqrt(G * R / 2)
    cen, vol, dat = vtk(name)
    r = vtk.rad; ux = dat["U"][:, 0]        # mean radius of each cell's points (centroid radius in the wedge)
    # proper area-weighted bulk velocity in a wedge: sum(u * dA) with dA proportional to vol / dx
    ubulk = float((ux * vol).sum() / vol.sum())
    rs = np.unique(np.round(r / R, 6))
    prof = [(float(x), float(ux[np.isclose(np.round(r / R, 6), x)].mean() / U)) for x in rs]
    y1 = (1 - rs.max()) * R                                    # distance of the first cell centre from the wall (approx, centroid)
    yplus = utau * y1 / nu
    last = {k: v[-1] for k, v in L["res"].items()}
    first = {k: next(x for x in v if x is not None) for k, v in L["res"].items()}
    out = dict(name=name, cs=meta.get("cs", 0.5), model=meta["model"], nr=meta["nr"], cells=meta["nr"] * 4, U=U, re=re, G=G,
               dp100=G * RHO * 100 / 1000, f=f, hand_f=hand_f, hand_dp100=kpa100(hand_f, U),
               diff_pct=(f / hand_f - 1) * 100, utau=utau, yplus=yplus, ksplus=utau * EPS / nu,
               tau_w=RHO * G * R / 2, ubulk=ubulk, mass_err_pct=(ubulk / U - 1) * 100, profile=prof,
               iters=len(L["it"]), clock=L["clock"], res_first=first, res_last=last, converged=L["converged"])
    if meta["model"] == "laminar":
        out["umax_ratio"] = float(ux.max() / U)
    return out, L


def main():
    os.makedirs(OUT, exist_ok=True)
    res = {"inputs": dict(D_mm=D * 1000, rho=RHO, mu_mPas=C.MU * 1000, nu=NU, eps_mm=EPS * 1000, Q_rated=C.Q_R, U_rated=C.vel(1.0),
                          mu_lam_mPas=C.MU_LAM * 1000, wedge_deg=C.WEDGE, flows=C.FLOWS)}
    U1 = C.vel(1.0); RE1 = U1 * D / NU
    hand = dict(re=RE1, f_colebrook=colebrook(RE1), f_swamee=swamee(RE1), f_smooth=colebrook(RE1, 0.0),
                dp_part5=R15["dp"], f_part5=R15["f"])
    hand["dp_colebrook"] = kpa100(hand["f_colebrook"], U1)
    hand["dp_smooth"] = kpa100(hand["f_smooth"], U1)
    res["hand"] = hand

    turb, logs = [], {}
    for fr in C.FLOWS:
        u = C.vel(fr); re = u * D / NU
        o, L = straight_case(f"turb_{int(fr * 100)}", colebrook(re)); o["frac"] = fr; o["swamee_f"] = swamee(re)
        turb.append(o); logs[o["name"]] = L
    res["turb"] = turb
    base = next(t for t in turb if t["frac"] == 1.0)
    res["ks_match_mm"] = ks_for_f(base["f"], base["re"]) * 1000          # roughness at which Colebrook agrees with the CFD

    mesh = []
    for nr in C.NR_STUDY:
        nm = "turb_100" if nr == C.NR_BASE else f"mesh_{nr}"
        o, _ = straight_case(nm, hand["f_colebrook"]); mesh.append(o)
    res["mesh"] = mesh
    res["mesh_spread_pct"] = (max(m["G"] for m in mesh) - min(m["G"] for m in mesh)) / base["G"] * 100

    sm, _ = straight_case("smooth_ke", hand["f_smooth"]); res["smooth_ke"] = sm
    cs1, _ = straight_case("turb_cs1", hand["f_colebrook"]); res["cs1"] = cs1
    res["sst"] = []
    for nm, _, _ in C.SST_MESHES:
        o, Ls = straight_case(nm, hand["f_smooth"])
        g = Ls["grad"]; o["grad_settle_pct"] = (max(g[-800:]) - min(g[-800:])) / g[-1] * 100
        res["sst"].append(o)
    sst = next(o for o in res["sst"] if o["name"] == "sst_fine")
    # wall-resolved SST: first cell height from the graded mesh, y+ of the first cell centre
    re_l = U1 * D / (C.MU_LAM / RHO)
    lam, Llam = straight_case("lam_60", 64 / re_l)
    lam["exact_G"] = 32 * (C.MU_LAM / RHO) * U1 / D ** 2
    res["lam"] = lam

    # energy and order-of-magnitude checks at the rated flow
    dp = base["dp100"] * 1000
    res["energy"] = dict(power_W_per_100m=C.Q_R / 3600 * dp, dT_K_per_100m=dp / (RHO * CP * 1000))

    # ------------------------------------------------ bend
    bm = json.load(open(os.path.join(C.RUN, "bend_15", "meta.json")))
    Lb = log_series("bend_15")
    cen, vol, dat = vtk("bend_15")
    Rb = B.RB_D * D
    x, y, z = cen.T
    up = (x < 0); dn = (y > Rb) & ~up; bd = ~up & ~dn
    s = np.where(up, x, np.where(dn, Rb * math.pi / 2 + (y - Rb), Rb * np.arctan2(x, Rb - y)))
    ux, uy, uz = dat["U"].T
    # unit tangent at each cell
    th = np.where(up, 0.0, np.where(dn, math.pi / 2, np.arctan2(x, Rb - y)))
    ut = ux * np.cos(th) + uy * np.sin(th)
    p = dat["p"]
    nslice = []
    edges = np.concatenate([np.linspace(-B.LU_D * D, 0, B.NU_ + 1), np.linspace(0, Rb * math.pi / 2, B.NB + 1)[1:],
                            Rb * math.pi / 2 + np.linspace(0, B.LD_D * D, B.ND + 1)[1:]])
    idx = np.clip(np.searchsorted(edges, s) - 1, 0, len(edges) - 2)
    sl_s, sl_p, sl_u = [], [], []
    # area weight: in the bend a cell's volume grows with its distance from the bend centre, so divide that out
    rloc = np.where(bd, np.hypot(x, Rb - y), Rb)
    aw = vol * Rb / rloc
    for i in range(len(edges) - 1):
        m = idx == i
        w = aw[m]
        sl_s.append(float((edges[i] + edges[i + 1]) / 2)); sl_p.append(float((p[m] * w).sum() / w.sum())); sl_u.append(float((ut[m] * w).sum() / w.sum()))
    sl_s, sl_p, sl_u = map(np.array, (sl_s, sl_p, sl_u))
    Lbend = Rb * math.pi / 2
    fu = (sl_s > -30 * D) & (sl_s < -8 * D)
    au = np.polyfit(sl_s[fu], sl_p[fu], 1)
    q = U1 * U1 / 2
    G_dev = base["G"]                                   # fully developed gradient from the cyclic run (kinematic)
    # downstream: local gradient in 4 D windows, relative to the developed one
    win = []
    for a0 in range(0, int(B.LD_D) - 2, 4):
        m = (sl_s > Lbend + a0 * D) & (sl_s < Lbend + (a0 + 4) * D)
        if m.sum() > 2: win.append((a0, float(-np.polyfit(sl_s[m], sl_p[m], 1)[0] / G_dev)))
    rec_i = next(i for i in range(len(win)) if all(abs(r - 1) < 0.01 for _, r in win[i:]))
    recovery_D = float(win[rec_i][0])
    # K: lines fitted where the flow is developed again (55 to 78 D after the bend)
    fd = (sl_s > Lbend + 55 * D) & (sl_s < Lbend + 78 * D)
    ad = np.polyfit(sl_s[fd], sl_p[fd], 1)
    K_total = (np.polyval(au, 0) - np.polyval(ad, Lbend)) / q
    c_dn = np.mean(sl_p[fd] + G_dev * sl_s[fd]); c_up = np.mean(sl_p[fu] + G_dev * sl_s[fu])
    K_anch = (np.polyval(au, 0) - (c_dn - G_dev * Lbend)) / q          # downstream line with the developed slope
    K_cyc = (c_up - (c_dn - G_dev * Lbend)) / q                         # both lines with the developed slope
    fs = (sl_s > Lbend + 20 * D) & (sl_s < Lbend + 35 * D); ads = np.polyfit(sl_s[fs], sl_p[fs], 1)
    K_short = (np.polyval(au, 0) - np.polyval(ads, Lbend)) / q         # a fit window inside the recovery zone (the trap)
    K_lo, K_hi = min(K_total, K_anch, K_cyc), max(K_total, K_anch, K_cyc)
    f_up = -au[0] * 2 * D / U1 ** 2
    K_excess = K_total - f_up * Lbend / D
    # correlations
    fT_crane = 0.021                    # Crane TP-410 fully turbulent friction factor for 1.5 in. pipe
    alpha = math.pi / 2; sn = math.sin(alpha / 2); fd_ = hand["f_colebrook"]
    K_rennels = fd_ * alpha * B.RB_D + (0.10 + 2.4 * fd_) * sn + 6.6 * fd_ * (math.sqrt(sn) + sn) / B.RB_D ** (4 * alpha / math.pi)
    K_crane = 14 * fT_crane
    K_part5 = 30 * R15["f"]             # Part 5 of the sizing series: elbows as L/D = 30
    # Ito (1960) as given by Blevins (1984), turbulent, De^2 > 360
    alpha_c = 0.95 + 4.42 * (1 / B.RB_D) ** 1.96
    K_ito = 0.00431 * alpha_c * 90 * RE1 ** -0.17 * B.RB_D ** 0.84
    # flow through the first and last slices (straight pipe, uniform slice length, so sum(u_t * V) / dx is the volume flow)
    q_first, q_last = phi_sum("bend_15", "inlet"), phi_sum("bend_15", "outlet")
    mass = (abs(q_last) / abs(q_first) - 1) * 100
    pv = dict(p=(np.polyval(au, -20 * D)))
    # convergence: change of the bend pressure loss between iteration 250 and the final one
    c2, v2, d2 = vtk("bend_15", 250)
    x2, y2, z2 = c2.T
    m_in = (x2 < -19.5 * D) & (x2 > -20.5 * D); m_in1 = (x < -19.5 * D) & (x > -20.5 * D)
    dp_change = abs((d2["p"][m_in] * v2[m_in]).sum() / v2[m_in].sum() - (p[m_in1] * vol[m_in1]).sum() / vol[m_in1].sum()) / ((p[m_in1] * vol[m_in1]).sum() / vol[m_in1].sum()) * 100
    # first-cell y+ in the straight part of the bend mesh: outer-block cells 0.05 R thick at the block mid-line
    yplus_b = U1 * math.sqrt(f_up / 8) * (R - B.S_IN * R) / B.NR / 2 / NU
    res["bend"] = dict(lu_d=B.LU_D, ld_d=B.LD_D, nc_poly=4 * B.NC, yplus=yplus_b, cells=bm["cells"], iters=len(Lb["it"]), converged=Lb["converged"], clock=Lb["clock"], rb_d=B.RB_D,
                       K_total=K_total, K_anch=K_anch, K_cyc=K_cyc, K_lo=K_lo, K_hi=K_hi, K_short=K_short, K_excess=K_excess, grad_windows=win, f_upstream=f_up, f_cyclic=base["f"],
                       f_up_vs_cyclic_pct=(f_up / base["f"] - 1) * 100, K_rennels=K_rennels, K_crane=K_crane, K_ito=K_ito,
                       K_part5=K_part5, diff_rennels_pct=(K_total / K_rennels - 1) * 100, diff_crane_pct=(K_total / K_crane - 1) * 100,
                       diff_ito_pct=(K_total / K_ito - 1) * 100, recovery_D=recovery_D, mass_err_pct=mass, q_in=abs(q_first), q_out=abs(q_last), q_design=C.Q_R / 3600,
                       dp_bend_kpa=K_total * RHO * q / 1000, dp_change_250_pct=dp_change,
                       res_last={k: v[-1] for k, v in Lb["res"].items()})
    L1 = logs["turb_100"]
    res["monitor"] = dict(it=L1["it"][:600], dp100=[g * RHO * 100 / 1000 for g in L1["grad"][:600]],
                          res_it=L1["it"][::10], res={k: v[::10] for k, v in L1["res"].items()},
                          settle_it={str(tol): L1["it"][next(i for i in range(len(L1["grad"])) if all(abs(x / L1["grad"][-1] - 1) < tol for x in L1["grad"][i:]))]
                                     for tol in (1e-2, 1e-3, 1e-4)})
    res["bend_monitor"] = dict(it=Lb["it"][::2], res={k: v[::2] for k, v in Lb["res"].items()})
    res["solve_check"] = {os.path.basename(c): solve_check(os.path.basename(c)) for c in sorted(glob.glob(os.path.join(C.RUN, "*"))) if os.path.isdir(c)}
    frozen = {k: v["frozen"] for k, v in res["solve_check"].items() if v["frozen"]}
    print("solve check (zero-iteration solves):", "FROZEN " + str(frozen) if frozen else "no field skipped before convergence")
    if frozen: raise SystemExit("A field stopped being solved before the run settled: add minIter 1 and rerun " + str(frozen))
    json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=lambda o: float(o) if np.ndim(o) == 0 else [float(x) for x in np.ravel(o)])

    # ------------------------------------------------ browser data
    def rnd(a, n=4): return [round(float(v), n) for v in a]
    # bend: pressure along the centreline (kPa relative to the outlet), hand-calc line, midplane speed field
    sD = sl_s / D; pk = sl_p * RHO / 1000
    hand_line = []          # straight-pipe Colebrook friction everywhere + the Rennels K as a step spread over the bend
    pout = 0.0
    G_h = hand["f_colebrook"] / D * q
    for ss in sl_s:
        rem = (sl_s[-1] + (edges[-1] - sl_s[-1]) - ss)         # distance to the outlet
        k_add = K_rennels * q * (1.0 if ss < 0 else (1 - min(ss, Lbend) / Lbend) if ss <= Lbend else 0.0)
        hand_line.append((G_h * rem + k_add) * RHO / 1000)
    # midplane field (z ~ 0), s in [-3D, Lbend + 12D]
    mz = np.abs(z) < 0.12 * R
    sel = mz & (s > -4.5 * D) & (s < Lbend + 13 * D)
    speed = np.sqrt(ux ** 2 + uy ** 2 + uz ** 2) / U1
    gx = np.linspace(-3.0 * D, Rb + R * 1.05, 100); gy = np.linspace(-R * 1.05, Rb + 12 * D, 260)
    GX, GY = np.meshgrid(gx, gy)
    F = griddata((x[sel], y[sel]), speed[sel], (GX, GY), method="linear")
    # mask outside the pipe
    def inside(px, py):
        if px < 0: return abs(py) <= R
        if py > Rb: return abs(px - Rb) <= R
        rr = math.hypot(px, py - Rb); return abs(rr - Rb) <= R
    mask = np.vectorize(inside)(GX, GY)
    F = np.where(mask & np.isfinite(F), F, -1)
    # cross-section at the bend exit and 5 D after: secondary flow vectors (in-plane) and speed
    def section(s0):
        m = np.abs(s - s0) < 0.25 * D * (1 if s0 > Lbend else 0.3)
        th0 = math.pi / 2 if s0 >= Lbend else s0 / Rb
        o, n, b = B.frame(("d", s0 - Lbend) if s0 >= Lbend else ("b", th0), D)
        rel = cen[m] - np.array(o)
        a = rel @ np.array(n); c = rel @ np.array(b)
        un = dat["U"][m] @ np.array(n); ub = dat["U"][m] @ np.array(b)
        t = np.cross(n, b); utt = dat["U"][m] @ t
        return dict(a=rnd(a / R, 3), c=rnd(c / R, 3), ua=rnd(un / U1, 3), uc=rnd(ub / U1, 3), ut=rnd(utt / U1, 3))
    bend_js = dict(D=D, Rb=Rb, Lbend_D=Lbend / D, s_D=rnd(sD, 3), p_kpa=rnd(pk, 3), hand_kpa=rnd(hand_line, 3),
                   K_total=round(K_total, 3), K_rennels=round(K_rennels, 3), K_crane=round(K_crane, 3), K_ito=round(K_ito, 3),
                   field=dict(x0=float(gx[0] / D), x1=float(gx[-1] / D), y0=float(gy[0] / D), y1=float(gy[-1] / D),
                              nx=len(gx), ny=len(gy), v=[round(float(v), 3) for v in F.ravel()]),
                   sec_exit=section(Lbend), sec_5d=section(Lbend + 5 * D), recovery_D=round(recovery_D, 1),
                   re=RE1, yplus=yplus_b, mass_err_pct=mass, K_lo=round(K_lo, 3), K_hi=round(K_hi, 3), K_short=round(K_short, 3), cells=bm["cells"],
                   diff_ito_pct=(K_total / K_ito - 1) * 100)
    json.dump(bend_js, open(os.path.join(OUT, "bend.json"), "w"), separators=(",", ":"))

    def case_js(o, hand_f, label):
        return dict(label=label, U=o["U"], re=o["re"], f=o["f"], hand_f=hand_f, dp100=o["dp100"], hand_dp100=kpa100(hand_f, o["U"]),
                    diff_pct=(o["f"] / hand_f - 1) * 100, profile=[[round(a, 4), round(b, 4)] for a, b in o["profile"]],
                    yplus=o["yplus"], mass_err_pct=o["mass_err_pct"], umax_ratio=o.get("umax_ratio"))
    straight_js = dict(D=D, rho=RHO,
                       turb=[case_js(t, t["hand_f"], f"{int(t['frac'] * 100)}% of rated") | dict(frac=t["frac"], q=t["frac"] * C.Q_R, swamee_f=t["swamee_f"]) for t in turb],
                       lam=case_js(lam, lam["hand_f"], "Laminar, 60 mPa·s oil") | dict(q=C.Q_R, exact_G=lam["exact_G"]),
                       smooth=case_js(sm, sm["hand_f"], "Smooth wall, k-epsilon"),
                       sst=case_js(sst, sst["hand_f"], "Smooth wall, SST"),
                       sst_series=[dict(name=o["name"], nr=o["nr"], yplus=o["yplus"], f=o["f"], diff_pct=o["diff_pct"]) for o in res["sst"]])
    # monitors: the rated-flow run (residuals and pressure gradient), every 20th iteration
    Lb100 = logs["turb_100"]
    keep = list(range(0, len(Lb100["it"]), 20)) + [len(Lb100["it"]) - 1]
    straight_js["monitor"] = dict(it=[Lb100["it"][i] for i in keep], grad_kpa=[round(Lb100["grad"][i] * RHO * 100 / 1000, 4) for i in keep],
                                  res={k: [float(f"{v[i]:.3g}") if v[i] else None for i in keep] for k, v in Lb100["res"].items()})
    B_ = res["bend"]
    straight_js["checks"] = [
        dict(k="lam", label="Laminar vs Hagen–Poiseuille (exact)", d=(lam["G"] / lam["exact_G"] - 1) * 100),
        dict(k="sst", label="Smooth wall, SST, fine mesh vs Colebrook", d=sst["diff_pct"]),
        dict(k="smooth", label="Smooth wall, k-epsilon vs Colebrook", d=sm["diff_pct"]),
        dict(k="rough", label="Rough wall, k-epsilon vs Colebrook 0.045 mm", d=base["diff_pct"]),
        dict(k="ito", label="Bend K vs Ito (1960)", d=B_["diff_ito_pct"]),
        dict(k="ren", label="Bend K vs Rennels & Hudson (2012)", d=B_["diff_rennels_pct"]),
        dict(k="crane", label="Bend K vs Crane TP-410", d=B_["diff_crane_pct"])]
    straight_js["mesh_spread_pct"] = res["mesh_spread_pct"]
    json.dump(straight_js, open(os.path.join(OUT, "straight.json"), "w"), separators=(",", ":"), default=float)
    for f_ in ("bend.json", "straight.json"):
        print(f_, os.path.getsize(os.path.join(OUT, f_)) // 1024, "KB")
    summary(res)


def summary(r):
    h = r["hand"]; b = next(t for t in r["turb"] if t["frac"] == 1)
    print(f"Hand: Re {h['re']:.0f} f_C {h['f_colebrook']:.5f} ({h['dp_colebrook']:.2f} kPa) f_SJ {h['f_swamee']:.5f} (Part5 {h['dp_part5']:.2f}) smooth {h['f_smooth']:.5f} ({h['dp_smooth']:.2f})")
    for t in r["turb"]:
        print(f" turb {t['frac']:.2f}: Re {t['re']:.0f} f {t['f']:.5f} hand {t['hand_f']:.5f} dp {t['dp100']:.2f}/{t['hand_dp100']:.2f} diff {t['diff_pct']:+.1f}% y+ {t['yplus']:.0f} ks+ {t['ksplus']:.1f} mass {t['mass_err_pct']:+.4f}% iters {t['iters']} res {t['res_last']}")
    for m in r["mesh"]:
        print(f" mesh nr {m['nr']}: dp {m['dp100']:.3f} y+ {m['yplus']:.0f}")
    print(f" mesh spread {r['mesh_spread_pct']:.2f}%   ks to match CFD {r['ks_match_mm']:.4f} mm")
    for s in [r["smooth_ke"]] + r["sst"]:
        print(f" {s['name']}: f {s['f']:.5f} vs {s['hand_f']:.5f} diff {s['diff_pct']:+.1f}% y+ {s['yplus']:.2f}")
    l = r["lam"]; print(f" lam: Re {l['re']:.0f} G {l['G']:.5f} exact {l['exact_G']:.5f} diff {(l['G'] / l['exact_G'] - 1) * 100:+.3f}% umax/ub {l['umax_ratio']:.4f}")
    print(" energy", r["energy"])
    print(" bend", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in r["bend"].items()})


if __name__ == "__main__":
    main()
