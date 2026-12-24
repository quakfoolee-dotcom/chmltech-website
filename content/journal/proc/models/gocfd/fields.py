"""Resample solved flows and temperature snapshots for the figures and the live figure -> fields/<case>.json.
Velocities are cell-centred from the face fluxes the energy solver uses (rotating frame), turned into the absolute
frame by adding Omega r. Areas come from the structured (r, theta, z) grid, so they are approximate where the mesh is
graded; the fields are for drawing, not for numbers in the text.
Usage: python3 fields.py <case> [<snapshot prefix>]"""
import json, os, sys
import numpy as np
import energy as E

HERE = os.path.dirname(os.path.abspath(__file__))


def edges(c, lo, hi):
    e = np.empty(len(c) + 1); e[0], e[-1] = lo, hi; e[1:-1] = 0.5 * (c[1:] + c[:-1]); return e


def velocities(G):
    g = G["g"]; rc, zc = G["rc"], G["zc"]; NT = G["NT"]
    re_ = edges(rc, g["r_shaft"], g["R"]); ze = edges(zc, 0.0, g["H"]); dth = 2 * np.pi / NT
    dr = np.diff(re_); dz = np.diff(ze)
    Ar = re_[None, None, :] * dth * dz[:, None, None]                     # (NZ,1,NR+1)
    At = dr[None, None, :] * dz[:, None, None]                            # (NZ,1,NR)
    Az = (rc * dr * dth)[None, None, :]                                   # (1,1,NR)
    ur = 0.5 * (G["Fr"][:, :, 1:] / Ar[:, :, 1:] + G["Fr"][:, :, :-1] / Ar[:, :, :-1])
    ut = 0.5 * (G["Ft"] + np.roll(G["Ft"], 1, axis=1)) / At
    uz = 0.5 * (G["Fz"][1:] + G["Fz"][:-1]) / Az
    ut_abs = ut + G["omega"] * rc[None, None, :]
    return ur, ut_abs, uz, re_, ze


def export(case, avg=None, snap=None, snap_index=-1, feed_th0=0.0):
    G = E.build(case, avg_dir=avg); g = G["g"]
    ur, ut, uz, re_, ze = velocities(G)
    k_feed = int(np.argmin(abs(G["zc"] - (g["H"] - 0.05 * g["T"]))))
    tip = G["omega"] * g["arm_r1"]
    out = dict(case=os.path.basename(case), T=g["T"], R=g["R"], H=g["H"], r_shaft=g["r_shaft"], arm=[g["arm_r0"], g["arm_r1"]],
               bar=[g["bar_z0"], g["bar_z1"]], rpm=G["meta"]["rpm"], mu=G["meta"]["mu"], omega=G["omega"], tip=tip,
               rc=G["rc"].round(5).tolist(), zc=G["zc"].round(5).tolist(), redges=re_.round(5).tolist(), zedges=ze.round(5).tolist(), NT=G["NT"],
               k_feed=k_feed,
               # azimuthal means in the r-z plane (absolute frame), as fractions of the tip speed
               rz=dict(ur=(ur.mean(1) / tip).round(4).tolist(), uz=(uz.mean(1) / tip).round(4).tolist(),
                       speed=(np.sqrt(ur ** 2 + ut ** 2 + uz ** 2).mean(1) / tip).round(4).tolist(), ut=(ut.mean(1) / tip).round(4).tolist()),
               # horizontal plane at the feed depth, rotating-frame angles (anchor arms at theta = 0 and pi)
               top=dict(ur=(ur[k_feed] / tip).round(4).tolist(), ut=(ut[k_feed] / tip).round(4).tolist()))
    if snap:
        NZ, NT, NR = G["NZ"], G["NT"], G["NR"]; N = NZ * NT * NR
        raw = np.fromfile(snap + "_snap.bin", dtype=np.float64); rec = 1 + 2 * N; ns = raw.size // rec
        r = raw[: ns * rec].reshape(ns, rec); t = r[snap_index, 0]; T = r[snap_index, 1:1 + N].reshape(NZ, NT, NR)
        Vv = G["V"]; Tm = float((T * Vv).sum() / Vv.sum()); ex = T - Tm; exmax = float(ex.max())
        kz, jt, ir = np.unravel_index(int(np.argmax(ex)), ex.shape)
        out["snap"] = dict(t=float(t), T_mean=Tm, excess_max=exmax, where=[float(G["rc"][ir]), float(G["thc"][jt]), float(G["zc"][kz])],
                           feed_theta_rot=float((feed_th0 - G["omega"] * t) % (2 * np.pi)),
                           top=(ex[k_feed] / exmax).round(3).tolist(),
                           rz_at_max=(ex[:, jt, :] / exmax).round(3).tolist(), theta_max=float(G["thc"][jt]),
                           depth_profile=(ex.max(axis=(1, 2)) / exmax).round(3).tolist())
    os.makedirs(os.path.join(HERE, "fields"), exist_ok=True)
    p = os.path.join(HERE, "fields", os.path.basename(case) + ".json"); json.dump(out, open(p, "w"), separators=(",", ":"))
    return p


if __name__ == "__main__":
    c = sys.argv[1]; avg = os.path.join(c, "avg") if os.path.exists(os.path.join(c, "avg", "phi_mean.npy")) else None
    print(export(c, avg, sys.argv[2] if len(sys.argv) > 2 else None))
