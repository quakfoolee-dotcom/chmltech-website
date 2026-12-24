"""Checks of the energy solver (src/energy) on the lab grid -> validation.json
1 energy conservation: insulated vessel, steady feed, all oxidant dissolved: mean rise must equal Q/(rho cp V)
2 cooling of a nearly uniform batch (small Biot): mean must follow the exact exponential of the lumped model
3 advection accuracy: a blob carried round once by rigid rotation (u_theta = omega r): peak loss and centroid shift
4 quench thermodynamics: well-mixed pour with no cooling: final temperature must equal the adiabatic mixing value"""
import json, sys
import numpy as np
import energy as E, props as P

CASE = sys.argv[1] if len(sys.argv) > 1 else "cases/lab_200rpm_200cP_laminar_medium"
G = E.build(CASE); g = G["g"]
ONLY = sys.argv[2].split(",") if len(sys.argv) > 2 else ["1", "2", "3", "4"]
import os
prev = json.load(open("validation.json")) if os.path.exists("validation.json") else {}
rho, cp, k = 1835.0, float(P.cp(0.96)), P.K_ACID
V = G["V"].sum(); out = {"case": CASE, "grid": [G["NR"], G["NT"], G["NZ"]], "flux_divergence_rel": G["div_rel"]}
z = E.feed_zone(g)

# 1 conservation
Q_mol = 0.01; tf = 20.0
r = E.run(G, "/tmp/val1", 0, tend=60.0, Tj=10, T0=10, Uw=0.0, rho=rho, cp=cp, k_mol=k, dH=116.3e3, tau=2.0,
          feed_rate=Q_mol / tf, t_on=0, t_off=tf, zone=z, ts_dt=0.5)
ts = r["ts"]; expect = Q_mol * 116.3e3 / (rho * cp * V)
out["conservation"] = dict(expected_rise=expect, mean_rise=float(ts["T_mean"][-1] - 10), rel_err=float((ts["T_mean"][-1] - 10) / expect - 1),
                           undissolved_left_mol=float(ts["s_total_mol"][-1]), dt=r["dt"])
# 2 cooling with small Biot (U = 5 W/m2K): compare mean with exp(-UA t / (rho cp V))
U = 5.0; A = G["Aw"].sum(); tend = 300.0
r = E.run(G, "/tmp/val2", 0, tend=tend, Tj=0, T0=40, Uw=U, rho=rho, cp=cp, k_mol=k, ts_dt=5.0, zone=z)
ts = r["ts"]; ex = 40 * np.exp(-U * A * ts["t"] / (rho * cp * V))
out["cooling"] = dict(U=U, A=A, max_abs_dev_K=float(np.abs(ts["T_mean"] - ex).max()), final_model=float(ts["T_mean"][-1]), final_exact=float(ex[-1]))
# 3 rigid rotation of a blob
H = dict(G); w = 2 * np.pi * 1.0
dth = 2 * np.pi / G["NT"]
H["Fr"] = np.zeros_like(G["Fr"]); H["Fz"] = np.zeros_like(G["Fz"]); H["Ft"] = w * G["V"] / dth
H["Dr_t"] = 0 * G["Dr_t"]; H["Dt_t"] = 0 * G["Dt_t"]; H["Dz_t"] = 0 * G["Dz_t"]; H["omega"] = 0.0
# blob: feed for a short time at the zone, then carried round for one period
zb = E.feed_zone(g, 0.30, 0.06)
r = E.run(H, "/tmp/val3", 0, tend=1.0 + 0.05, Tj=0, T0=0, Uw=0.0, rho=rho, cp=cp, k_mol=0.0, dH=1.0, tau=1e9,
          feed_rate=1e-3, t_on=0, t_off=0.05, zone=zb, ts_dt=0.05, snap_dt=0.05, cfl=0.4)
raw = np.fromfile("/tmp/val3_snap.bin"); n = G["NR"] * G["NT"] * G["NZ"]
snaps = raw.reshape(-1, 1 + 2 * n)
i0 = int(np.argmin(np.abs(snaps[:, 0] - 0.05))); i1 = int(np.argmin(np.abs(snaps[:, 0] - 1.05)))
s0 = snaps[i0, 1 + n:].reshape(G["NZ"], G["NT"], G["NR"]); s2 = snaps[i1, 1 + n:].reshape(G["NZ"], G["NT"], G["NR"])
out["rotation"] = dict(times=[float(snaps[i0, 0]), float(snaps[i1, 0])], peak_retained=float(s2.max() / max(s0.max(), 1e-30)),
                       total_retained=float((s2 * G["V"]).sum() / max((s0 * G["V"]).sum(), 1e-30)),
                       cells_per_blob_width=float(2 * 0.06 * g["T"] / (2 * np.pi * 0.3 * g["T"] / G["NT"])))
# 4 quench thermodynamics (no cooling, long mixing time); vessel volume is the final volume
y_final = 0.434
m_tot = 1700.0 * V; m_acid = y_final * m_tot; cw = (m_tot - m_acid) / V
yy = np.linspace(0, 1, 2001); tq = P.q_mix(yy); tq[0] = 0.0; tc = P.cp(0.96 * yy)
zq = E.feed_zone(g, 0.30, 0.05)
r = E.run(G, "/tmp/val4", 1, tend=400.0, Tj=0, T0=25.0, Uw=0.0, rho=1700.0, cp=float(P.cp(0.4)), k_mol=0.45,
          feed_rate=m_acid / 30.0, t_on=0, t_off=30.0, cw=cw, T_in=25.0, cp_in=float(P.cp(0.96)), zone=zq,
          tables=(yy, tq, tc), ts_dt=5.0)
ts = r["ts"]
out["quench_thermo"] = dict(y_final_target=y_final, y_mean_end=float(ts["y_mean"][-1]), T_mean_end=float(ts["T_mean"][-1]),
                            T_adiabatic_props=float(P.t_adiabatic_mix(ts["y_mean"][-1], 25.0, 25.0)),
                            T_max_end=float(ts["T_max"][-1]), T_max_ever=float(ts["T_max"].max()))
json.dump(out, open("validation.json", "w"), indent=1); print(json.dumps(out, indent=1))
