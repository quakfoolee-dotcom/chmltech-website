"""Export the solved mean flow of each impeller for figures and for the agitator post's 3D model:
two vertical (r, z) planes - through a baffle and midway between baffles - and a coarse 3D field of the whole tank
(cylindrical grid, periodic sectors unrolled to 360 deg). Velocities in m/s at 84 rpm, cylindrical components.
Usage: python3 export.py cases/<name> [out.json]"""
import json, math, os, sys
import numpy as np
from scipy.spatial import cKDTree
import reactor as R
import foamio, post


def sampler(m, U, k):
    tree = cKDTree(m.C)

    def f(r, th, z):
        """r, th (rad), z arrays (any shape) -> Ur, Ut, Uz, k by inverse-distance weighting of the 8 nearest cells."""
        imp_sec = math.radians(SEC)
        t = np.mod(th, imp_sec)                                    # rotational periodicity: cylindrical components repeat
        P = np.stack([r * np.cos(t), r * np.sin(t), z], -1).reshape(-1, 3)
        d, i = tree.query(P, k=8)
        wgt = 1.0 / np.maximum(d, 1e-6) ** 2; wgt /= wgt.sum(1, keepdims=True)
        u = (U[i] * wgt[..., None]).sum(1); kk = (k[i] * wgt).sum(1)
        tt = t.ravel()
        ur = u[:, 0] * np.cos(tt) + u[:, 1] * np.sin(tt); ut = -u[:, 0] * np.sin(tt) + u[:, 1] * np.cos(tt)
        sh = np.shape(r)
        return ur.reshape(sh), ut.reshape(sh), u[:, 2].reshape(sh), kk.reshape(sh)
    return f


def run(case, out=None):
    global SEC
    imp = post.imp_of(case); SEC = R.SECTOR[imp]; time = post.latest(case)
    m = foamio.Mesh(case)
    U, _ = foamio.read_field(case, time, "U", m); k, _ = foamio.read_field(case, time, "k", m)
    f = sampler(m, U, k)
    nr, nz = 48, 48
    rs = np.linspace(R.R_SHAFT + 0.01, R.R - 0.01, nr); zs = np.linspace(0.01, R.H - 0.01, nz)
    RR, ZZ = np.meshgrid(rs, zs, indexing="ij")
    tb = R.BAFFLES[imp][0]
    planes = {}
    for key, ang in (("baffle", tb + 2.0), ("midway", tb + 45.0)):
        ur, ut, uz, kk = f(RR, np.full_like(RR, math.radians(ang)), ZZ)
        planes[key] = dict(theta_deg=ang, ur=np.round(ur, 4).tolist(), ut=np.round(ut, 4).tolist(),
                           uz=np.round(uz, 4).tolist(), k=np.round(kk, 5).tolist())
    # coarse 3D field, whole tank
    n3 = (14, 36, 18)
    r3 = np.linspace(R.R_SHAFT + 0.02, R.R - 0.02, n3[0]); t3 = np.radians(np.arange(n3[1]) * 360.0 / n3[1]); z3 = np.linspace(0.03, R.H - 0.03, n3[2])
    A, B, Cc = np.meshgrid(r3, t3, z3, indexing="ij")
    ur, ut, uz, kk = f(A, B, Cc)
    res = dict(impeller=imp, name=R.NAMES[imp], rpm=R.RPM, tip_speed=math.pi * R.D * R.N, units="m/s, m2/s2",
               tank=dict(T=R.T, H=R.H, D=R.D, C=R.C, B=R.B, baffles_deg=[(b + j * SEC) % 360 for j in range(int(360 / SEC)) for b in R.BAFFLES[imp]]),
               note="Steady MRF, k-epsilon, frozen rotor; cylindrical components (ur outward, ut in the direction of rotation, uz up). Plane arrays are indexed [r][z] (plane_grid r first); field3d arrays [r][theta][z].",
               plane_grid=dict(r=np.round(rs, 4).tolist(), z=np.round(zs, 4).tolist()), planes=planes,
               field3d=dict(r=np.round(r3, 4).tolist(), theta_deg=np.round(np.degrees(t3), 2).tolist(), z=np.round(z3, 4).tolist(),
                            ur=np.round(ur, 3).tolist(), ut=np.round(ut, 3).tolist(), uz=np.round(uz, 3).tolist()))
    out = out or os.path.join(R.HERE, "..", "..", "..", "..", "..", "assets", "data", "cfd", "stirred", f"{imp}.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(res, open(out, "w"), separators=(",", ":"))
    return out, os.path.getsize(out)


if __name__ == "__main__":
    print(run(os.path.abspath(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else None))
