"""Map an SRF OpenFOAM case onto the structured (r, theta, z) grid, build the input for src/energy (C) and run it.
Usage (library): build(case, time) -> grid dict;  run_feed(...), run_quench(...)"""
import json, os, re, struct, subprocess, glob
import numpy as np
import foamio, props as P

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(HERE, "src", "energy")
_NUM = re.compile(r"[-+0-9.eE]+")


def read_surface_internal(case, time, name, nint):
    s = open(os.path.join(case, str(time), name)).read()
    i = s.index("internalField"); j = s.index("(", i); k = s.index(")", j)
    head = s[i:j]
    if "uniform" in head and "nonuniform" not in head:
        return np.full(nint, float(_NUM.findall(head.split("uniform")[1])[0]))
    return np.array(s[j + 1:k].split(), float)


def latest_time(case):
    ts = [d for d in os.listdir(case) if re.fullmatch(r"[0-9.]+", d) and d != "0"]
    return max(ts, key=float)


def _cluster(v, tol):
    u = np.sort(v); out = [u[0]]
    for x in u[1:]:
        if x - out[-1] > tol: out.append(x)
    return np.array(out)


def build(case, time=None, prt=0.85, avg_dir=None):
    meta = json.load(open(os.path.join(case, "meta.json"))); g = meta["vessel"]
    time = time or (None if avg_dir else latest_time(case))
    m = foamio.Mesh(case)
    C = m.C; r = np.hypot(C[:, 0], C[:, 1]); th = np.arctan2(C[:, 1], C[:, 0]) % (2 * np.pi); z = C[:, 2]
    rc = _cluster(r, 1e-6 * g["T"]); zc = _cluster(z, 1e-6 * g["T"]); thc = _cluster(th, 1e-6)
    NR, NT, NZ = len(rc), len(thc), len(zc)
    assert NR * NT * NZ == m.ncells, (NR, NT, NZ, m.ncells)
    ii = np.searchsorted(rc, r - 1e-6 * g["T"]); jj = np.searchsorted(thc, th - 1e-7) % NT; kk = np.searchsorted(zc, z - 1e-6 * g["T"])
    sid = kk * NT * NR + jj * NR + ii
    assert len(np.unique(sid)) == m.ncells
    V = np.zeros(m.ncells); V[sid] = m.V
    if avg_dir:
        phi = np.load(os.path.join(avg_dir, "phi_mean.npy")); nut = np.load(os.path.join(avg_dir, "nut_mean.npy"))
    else:
        phi = read_surface_internal(case, time, "phi", m.nint)
        nut = foamio.read_field(case, time, "nut", m)[0] if os.path.exists(os.path.join(case, str(time), "nut")) else np.zeros(m.ncells)
    alpha_t = np.zeros(m.ncells); alpha_t[sid] = nut / prt
    o = m.owner[:m.nint]; n = m.neigh
    so, sn = sid[o], sid[n]
    io, jo, ko = so % NR, (so // NR) % NT, so // (NR * NT)
    i_n, jn, kn = sn % NR, (sn // NR) % NT, sn // (NR * NT)
    Fr = np.zeros((NZ, NT, NR + 1)); Ft = np.zeros((NZ, NT, NR)); Fz = np.zeros((NZ + 1, NT, NR))
    Dr = np.zeros_like(Fr); Dt = np.zeros_like(Ft); Dz = np.zeros_like(Fz)
    d = np.linalg.norm(m.C[n] - m.C[o], axis=1)
    return_meta = dict(NR=NR, NT=NT, NZ=NZ)
    for f in range(m.nint):
        a_mol = 0.0
        alpha = 0.5 * (alpha_t[so[f]] + alpha_t[sn[f]])
        cond = m.magSf[f] / d[f]
        if jo[f] == jn[f] and ko[f] == kn[f]:
            i = max(io[f], i_n[f]); s = 1 if i_n[f] > io[f] else -1
            Fr[ko[f], jo[f], i] = s * phi[f]; Dr[ko[f], jo[f], i] = cond * alpha
        elif io[f] == i_n[f] and ko[f] == kn[f]:
            if (jo[f] + 1) % NT == jn[f]: jl, s = jo[f], 1
            else: jl, s = jn[f], -1
            Ft[ko[f], jl, io[f]] = s * phi[f]; Dt[ko[f], jl, io[f]] = cond * alpha
        else:
            k = max(ko[f], kn[f]); s = 1 if kn[f] > ko[f] else -1
            Fz[k, jo[f], io[f]] = s * phi[f]; Dz[k, jo[f], io[f]] = cond * alpha
    # geometric conductances (|S|/d) for molecular diffusion, added in run() with the chosen conductivity
    G = dict(Fr=Fr, Ft=Ft, Fz=Fz, Dr_t=Dr, Dt_t=Dt, Dz_t=Dz, V=V.reshape(NZ, NT, NR), rc=rc, thc=thc, zc=zc,
             NR=NR, NT=NT, NZ=NZ, meta=meta, g=g)
    Gr = np.zeros_like(Fr); Gt = np.zeros_like(Ft); Gz = np.zeros_like(Fz)
    for f in range(m.nint):
        cond = m.magSf[f] / d[f]
        if jo[f] == jn[f] and ko[f] == kn[f]: Gr[ko[f], jo[f], max(io[f], i_n[f])] = cond
        elif io[f] == i_n[f] and ko[f] == kn[f]:
            jl = jo[f] if (jo[f] + 1) % NT == jn[f] else jn[f]; Gt[ko[f], jl, io[f]] = cond
        else: Gz[max(ko[f], kn[f]), jo[f], io[f]] = cond
    G.update(Gr=Gr, Gt=Gt, Gz=Gz)
    Aw = np.zeros(m.ncells)
    for p in ("outer", "bottom"):
        fs = m.patch(p); np.add.at(Aw, sid[m.owner[fs]], m.magSf[fs])
    G["Aw"] = Aw.reshape(NZ, NT, NR); G["alpha_t"] = alpha_t.reshape(NZ, NT, NR)
    G["omega"] = 2 * np.pi * meta["rpm"] / 60
    G["div_rel"] = float(np.abs(Fr[:, :, 1:] - Fr[:, :, :-1] + Ft - np.roll(Ft, 1, axis=1) + Fz[1:] - Fz[:-1]).sum() /
                         (np.abs(Fr).sum() + np.abs(Ft).sum() + np.abs(Fz).sum()))
    return G


def write_input(G, path, mode, par, k_mol, rho, cp, tables=None):
    a_mol = k_mol / (rho * cp)
    Dr = G["Dr_t"] + a_mol * G["Gr"]; Dt = G["Dt_t"] + a_mol * G["Gt"]; Dz = G["Dz_t"] + a_mol * G["Gz"]
    Dt = np.where((G["Ft"] == 0) & (G["Gt"] == 0), 0.0, Dt)
    with open(path, "wb") as f:
        f.write(struct.pack("4i", G["NR"], G["NT"], G["NZ"], mode))
        p = np.zeros(32); p[:len(par)] = par; f.write(p.tobytes())
        for a in (G["V"], G["rc"], G["thc"], G["zc"], G["Fr"], G["Ft"], G["Fz"], Dr, Dt, Dz, G["Aw"], G["alpha_t"]):
            f.write(np.ascontiguousarray(a, dtype=np.float64).tobytes())
        if mode == 1:
            ty, tq, tc = tables
            f.write(np.array([float(len(ty))]).tobytes())
            for a in (ty, tq, tc): f.write(np.ascontiguousarray(a, dtype=np.float64).tobytes())
    return Dr, Dt, Dz


def stable_dt(G, Dr, Dt, Dz, cfl=0.4):
    V = G["V"]
    out = (np.maximum(G["Fr"][:, :, 1:], 0) + np.maximum(-G["Fr"][:, :, :-1], 0) + np.maximum(G["Ft"], 0) +
           np.maximum(-np.roll(G["Ft"], 1, axis=1), 0) + np.maximum(G["Fz"][1:], 0) + np.maximum(-G["Fz"][:-1], 0))
    dsum = Dr[:, :, 1:] + Dr[:, :, :-1] + Dt + np.roll(Dt, 1, axis=1) + Dz[1:] + Dz[:-1]
    return float(cfl / ((out + 2 * dsum) / V).max())


def run(G, prefix, mode, *, tend, Tj, T0, Uw, rho, cp, k_mol, dH=0.0, tau=60.0, feed_rate=0.0, t_on=0.0, t_off=0.0,
        th0=0.0, snap_dt=0.0, ts_dt=1.0, cw=0.0, T_in=0.0, cp_in=0.0, zone=None, safe_T=P.T_SAFE, hotT=100.0,
        acid_rich_y=0.6, tables=None, dt=None, cfl=0.4):
    zone = zone or {}
    par = [0, tend, G["omega"], rho, cp, k_mol, Uw, Tj, T0, dH, tau, feed_rate, t_on, t_off, th0, snap_dt, ts_dt,
           cw, T_in, cp_in, 0.85, zone.get("r", 0), zone.get("th_w", 0), zone.get("z0", 0), zone.get("z1", 0),
           zone.get("r_w", 0), safe_T, hotT, acid_rich_y]
    path = prefix + "_in.bin"
    Dr, Dt, Dz = write_input(G, path, mode, par, k_mol, rho, cp, tables)
    dt = dt or stable_dt(G, Dr, Dt, Dz, cfl)
    par[0] = dt
    write_input(G, path, mode, par, k_mol, rho, cp, tables)
    r = subprocess.run([EXE, path, prefix], capture_output=True, text=True)
    os.remove(path)
    if r.returncode: raise RuntimeError(r.stderr)
    ts = np.genfromtxt(prefix + "_ts.csv", delimiter=",", names=True)
    return dict(dt=dt, ts=ts, log=r.stderr.strip())


def feed_zone(g, frac_r=0.30, half=0.05):
    """Feed zone near the surface: centred at r = frac_r*T, half-size half*T (radial and arc), depth 2*half*T."""
    T = g["T"]; rz = frac_r * T; h = half * T
    return dict(r=rz, r_w=h, th_w=h / rz, z0=g["H"] - 2 * h, z1=g["H"] + 1.0)
