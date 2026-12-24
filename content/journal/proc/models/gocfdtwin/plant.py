"""Virtual plant: 3D temperature on frozen CFD flow fields (src/plant.c), run as a batch of segments.
Each segment has its own flow field (stirrer speed, slurry viscosity), heat multiplier, feed rate and coolant flow.
Flow fields are exported once from the OpenFOAM cases to flows/<name>.npz (float64, compressed) so that the twin
package does not need OpenFOAM.  Usage (library): run_batch(spec) -> dict of arrays."""
import json, os, struct, subprocess
import numpy as np
import geom, props as P, heat as HT

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(HERE, "src", "plant")
FLOWS = os.path.join(HERE, "flows")
RHO = geom.RHO; CP = float(P.cp(0.96)); K = P.K_ACID
DH = P.DH_SOL_WITH_GRAPHITE + 9e3          # J/mol KMnO4, as the GO paper (heat of solution with graphite + reaction heat)
KMNO4_PER_L = 9.0 / 0.255                  # g/L (Lakhe et al. 2020 recipe)
NS = 12                                    # lab-frame sectors for the aggregates (30 deg each)
TH_FEED = 15.0                             # deg: feed point, so that aggregate sector 0 is centred on it
# Lab-fixed candidate thermocouple positions (fractions of T for r, of H for z, degrees from the feed point)
PROBE_R = (0.15, 0.25, 0.33); PROBE_Z = (0.25, 0.50, 0.85); PROBE_TH = (0, 90, 180, 270)
PROBES = [(r, z, th) for r in PROBE_R for z in PROBE_Z for th in PROBE_TH]

# Flow fields: key -> (vessel, OpenFOAM case directory)
GO_CASES = os.path.join(HERE, "cases_go")
FLOWDEF = {
    "v100_40rpm_50cP": ("v100", 0.05, os.path.join(GO_CASES, "v100_40rpm_50cP_sst_medium")),
    "v100_40rpm_200cP": ("v100", 0.20, os.path.join(GO_CASES, "v100_40rpm_200cP_sst_medium")),
    "v100_20rpm_200cP": ("v100", 0.20, os.path.join(HERE, "cases", "v100_20rpm_200cP_laminar_medium")),
    "v10_86rpm_50cP": ("v10", 0.05, os.path.join(GO_CASES, "v10_86rpm_50cP_sst_medium")),
    "v10_86rpm_200cP": ("v10", 0.20, os.path.join(GO_CASES, "v10_86rpm_200cP_laminar_medium")),
}


def export_flow(key):
    """OpenFOAM case -> flows/<key>.npz (needs the case; done once)."""
    import energy as E
    v, mu, c = FLOWDEF[key]
    avg = os.path.join(c, "avg") if os.path.exists(os.path.join(c, "avg", "phi_mean.npy")) else None
    G = E.build(c, avg_dir=avg)
    a_mol = K / (RHO * CP)
    Dr = G["Dr_t"] + a_mol * G["Gr"]; Dt = G["Dt_t"] + a_mol * G["Gt"]; Dz = G["Dz_t"] + a_mol * G["Gz"]
    Dt = np.where((G["Ft"] == 0) & (G["Gt"] == 0), 0.0, Dt)
    os.makedirs(FLOWS, exist_ok=True)
    np.savez_compressed(os.path.join(FLOWS, key + ".npz"), Fr=G["Fr"], Ft=G["Ft"], Fz=G["Fz"], Dr=Dr, Dt=Dt, Dz=Dz,
                        V=G["V"], rc=G["rc"], thc=G["thc"], zc=G["zc"], Aw=G["Aw"], omega=G["omega"],
                        rpm=G["meta"]["rpm"], mu=mu, vessel=v, div_rel=G["div_rel"], model=G["meta"]["model"])


def load_flow(key):
    p = os.path.join(FLOWS, key + ".npz")
    if not os.path.exists(p): export_flow(key)
    d = dict(np.load(p))
    d["vessel"] = str(d["vessel"]); d["model"] = str(d["model"]); d["key"] = key
    for k in ("omega", "rpm", "mu", "div_rel"): d[k] = float(d[k])
    d["g"] = geom.vessel(d["vessel"]); d["NZ"], d["NT"], d["NR"] = d["V"].shape
    return d


def stable_dt(F, cfl=0.4):
    V = F["V"]
    out = (np.maximum(F["Fr"][:, :, 1:], 0) + np.maximum(-F["Fr"][:, :, :-1], 0) + np.maximum(F["Ft"], 0) +
           np.maximum(-np.roll(F["Ft"], 1, axis=1), 0) + np.maximum(F["Fz"][1:], 0) + np.maximum(-F["Fz"][:-1], 0))
    dsum = F["Dr"][:, :, 1:] + F["Dr"][:, :, :-1] + F["Dt"] + np.roll(F["Dt"], 1, axis=1) + F["Dz"][1:] + F["Dz"][:-1]
    return float(cfl / ((out + 2 * dsum) / V).max())


def jacket(vessel):
    """Jacket holdup heat capacity (J/K) and nominal coolant capacity rate (W/K): annular water jacket 25 mm wide over
    the wetted side and bottom; coolant flow chosen so the jacket turns over in ~90 s (assumed, stated)."""
    g = geom.vessel(vessel); Mj = 1000.0 * 0.025 * g["A_jacket"] * 4180.0
    return Mj, Mj / 90.0


def n_total(vessel):
    g = geom.vessel(vessel); return KMNO4_PER_L * g["V"] * 1000 / (P.M_KMNO4 * 1000)


def U_of(F):
    return HT.U_overall(F["vessel"], F["rpm"], F["mu"])[0]


def write_input(path, F, par, probes, state=None):
    g = F["g"]
    pr = np.array([p[0] * g["T"] for p in probes]); pz = np.array([p[1] * g["H"] for p in probes])
    pth = np.radians([TH_FEED + p[2] for p in probes])
    with open(path, "wb") as f:
        f.write(struct.pack("4i", F["NR"], F["NT"], F["NZ"], len(probes)))
        p = np.zeros(48); p[:len(par)] = par; f.write(p.tobytes())
        for a in (F["V"], F["rc"], F["thc"], F["zc"], F["Fr"], F["Ft"], F["Fz"], F["Dr"], F["Dt"], F["Dz"], F["Aw"], pr, pth, pz):
            f.write(np.ascontiguousarray(a, dtype=np.float64).tobytes())
        if state is not None:
            for a in (state["T"], state["s"]): f.write(np.ascontiguousarray(a, dtype=np.float64).tobytes())
            f.write(np.array([state["Tj"]]).tobytes())


def run_segment(F, prefix, t0, t1, *, feed_rate, mult, mccp, Tin, T0=10.0, tau=60.0, state=None, ts_dt=1.0, agg_dt=5.0,
                probes=PROBES, uw=None, dt=None):
    g = F["g"]; z = dict(r=0.30 * g["T"], r_w=0.05 * g["T"], th_w=0.05 / 0.30, z0=g["H"] - 0.10 * g["T"], z1=g["H"] + 1.0)
    Mj, _ = jacket(F["vessel"]); dt = dt or stable_dt(F)
    Tj0 = state["Tj"] if state is not None else Tin
    par = [dt, t0, t1, F["omega"], RHO, CP, U_of(F) if uw is None else uw, T0, DH, mult, tau, feed_rate, np.radians(TH_FEED), ts_dt, agg_dt,
           z["r"], z["r_w"], z["th_w"], z["z0"], z["z1"], Mj, mccp, Tin, Tj0, 1.0 if state is not None else 0.0, NS]
    path = prefix + "_in.bin"; write_input(path, F, par, probes, state)
    r = subprocess.run([EXE, path, prefix], capture_output=True, text=True); os.remove(path)
    if r.returncode: raise RuntimeError(r.stderr)
    nrow = 12 + len(probes)
    ts = np.fromfile(prefix + "_ts.bin").reshape(-1, nrow)
    M = F["NZ"] * F["NR"] * NS
    raw = open(prefix + "_agg.bin", "rb").read(); rec = 8 + 8 * M
    nrec = len(raw) // rec
    at = np.array([struct.unpack_from("d", raw, i * rec)[0] for i in range(nrec)])
    amean = np.stack([np.frombuffer(raw, np.float32, M, i * rec + 8) for i in range(nrec)]).reshape(nrec, F["NZ"], F["NR"], NS)
    amax = np.stack([np.frombuffer(raw, np.float32, M, i * rec + 8 + 4 * M) for i in range(nrec)]).reshape(nrec, F["NZ"], F["NR"], NS)
    N = F["NZ"] * F["NT"] * F["NR"]
    e = np.fromfile(prefix + "_end.bin")
    st = dict(T=e[:N], s=e[N:2 * N], Tj=float(e[2 * N]))
    for sfx in ("_ts.bin", "_agg.bin", "_end.bin"): os.remove(prefix + sfx)
    return ts, at, amean, amax, st, dt


def run_batch(spec, outdir):
    """spec: dict(name, vessel, tend, segments=[dict(t0, t1, flow, feed_rate, mult, coolant)]) where coolant is the
    fraction of nominal coolant flow. Saves <outdir>/<name>.npz and returns its path (cached)."""
    out = os.path.join(outdir, spec["name"] + ".npz")
    if os.path.exists(out): return out
    os.makedirs(outdir, exist_ok=True)
    state = None; parts = []
    for i, sg in enumerate(spec["segments"]):
        F = load_flow(sg["flow"]); _, mccp = jacket(F["vessel"])
        ts, at, amean, amax, state, dt = run_segment(F, os.path.join(outdir, f"{spec['name']}_{i}"), sg["t0"], sg["t1"],
                                                     feed_rate=sg["feed_rate"], mult=sg["mult"], mccp=mccp * sg["coolant"],
                                                     Tin=spec.get("Tin", 5.0), T0=spec.get("T0", 10.0), tau=spec.get("tau", 60.0),
                                                     state=state)
        parts.append((ts, at, amean, amax, F["key"], dt, sg))
    ts = np.concatenate([p[0] for p in parts]); at = np.concatenate([p[1] for p in parts])
    amean = np.concatenate([p[2] for p in parts]); amax = np.concatenate([p[3] for p in parts])
    k1 = np.r_[True, np.diff(ts[:, 0]) > 1e-9]; ts = ts[k1]          # segment ends repeat the next segment's first row
    k2 = np.r_[True, np.diff(at) > 1e-9]; at, amean, amax = at[k2], amean[k2], amax[k2]
    np.savez_compressed(out, ts=ts, at=at, amean=amean.astype(np.float32), amax=amax.astype(np.float32),
                        spec=json.dumps(spec), dts=np.array([p[5] for p in parts]), probes=np.array(PROBES, float))
    return out


TS_COLS = ["t", "T_mean", "T_max", "r_max", "th_max", "z_max", "Tj", "Q_wall", "s_mol", "released_J", "removed_J", "Tin"]
