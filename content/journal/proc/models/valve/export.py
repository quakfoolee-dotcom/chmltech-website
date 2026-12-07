"""Resample solved valve fields onto a regular (x, r) grid for the figures and the live figure.

Usage: python3 export.py            python3 export.py <case> ...   (writes fields/<case>.json, resampled fields for the figures; git-ignored, regenerated from the solved cases)
Each file holds the grid, a fluid mask from the known geometry, and per field a 2D list (rows = r, columns = x):
  speed  |U| over the mean speed in the pipe;
  cp     (p - p2) / (p1 - p2), with p1 and p2 at the IEC taps (single-phase) - the pressure coefficient;
  ux, ur axial and radial velocity over the mean pipe speed (for tracers);
  vap    vapour volume fraction 1 - alpha (cavitating runs).
"""
import json, os, sys
import numpy as np
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import post, foamio as F, valve as Vv, meshes as M

OUT = os.path.join(HERE, "fields")


def solid(kind, x, r, info):
    """True where (x, r) is inside a wall of the geometry."""
    R = Vv.R
    if kind == "orifice":
        return ((x >= 0) & (x <= Vv.E_PLATE) & (r >= Vv.D_O / 2)) | (r > R)
    Rst, Rs, Rp, Rb = info["Dstem"] / 2, info["Ds"] / 2, info["Dp"] / 2, info["Db"] / 2
    R1, R2 = info["Rstep"]
    ts, h, tp, Lc, Lt = info["ts"], info["h"], info["tp"], info["Lc"], info["Lt"]
    x2, x3, x4 = ts + h, ts + h + tp, ts + h + tp + Lc; Ls = Lt / 3
    s = np.zeros_like(x, bool)
    s |= (x < 0) & (r > R)
    s |= (x >= 0) & (x <= ts) & (r > Rs)
    s |= (x >= x2) & (x <= x3) & (r < Rp)
    s |= (x > x3) & (r < Rst)
    wall = np.where(x <= x4, Rb, np.where(x <= x4 + Ls, R1, np.where(x <= x4 + 2 * Ls, R2, R)))
    s |= (x > ts) & (r > wall)
    return s


def export(name, x0, x1, nx, rmax, nr, out_name=None):
    case = os.path.join(HERE, "cases", name)
    meta = json.load(open(os.path.join(case, "case.json")))
    t = post.latest(case); m = post.mesh(case)
    U, _ = F.read_field(case, t, "U", m)
    cav = meta["solver"] == "cav"
    if cav:
        p, _ = F.read_field(case, t, "p_rgh", m); a, _ = F.read_field(case, t, "alpha.water", m)
    else:
        p, _ = F.read_field(case, t, "p", m); p = p * Vv.RHO; a = np.ones(m.ncells)
    r0 = post.flow(case, t, meta)
    xs = np.linspace(x0, x1, nx); rs = np.linspace(0, rmax, nr)
    X, Rr = np.meshgrid(xs, rs)
    tree = cKDTree(np.c_[m.x, m.r])
    d, i = tree.query(np.c_[X.ravel(), Rr.ravel()])
    i = i.reshape(X.shape)
    info = {k: meta[k] for k in ("Dstem", "Ds", "Dp", "Db", "Rstep", "ts", "h", "tp", "Lc", "Lt") if k in meta}
    mask = ~solid(meta["kind"], X, Rr, info)
    Ub = r0["q_out"] / (np.pi * Vv.R ** 2)
    ux = U[:, 0] / Ub; ur = (U[:, 1] * m.C[:, 1] + U[:, 2] * m.C[:, 2]) / np.maximum(m.r, 1e-12) / Ub
    sp = np.linalg.norm(U, axis=1) / Ub
    cp = (p - r0["p2"]) / (r0["p1"] - r0["p2"])

    def grid(f, dgt=3):
        g = f[i]
        return [[round(float(v), dgt) if ok else None for v, ok in zip(row, mk)] for row, mk in zip(g, mask)]
    out = dict(name=name, kind=meta["kind"], lift=meta.get("lift"), solver=meta["solver"], x=[round(float(v), 6) for v in xs],
               r=[round(float(v), 6) for v in rs], Ub=Ub, p1=r0["p1"], p2=r0["p2"], q=r0["q_out"],
               p_min=r0["p_min"], x_min=r0["x_min"], r_min=r0["r_min"],
               fields=dict(speed=grid(sp), cp=grid(cp), ux=grid(ux), ur=grid(ur)))
    if cav: out["fields"]["vap"] = grid(1 - a, 3); out["p_abs"] = grid(p / 1e3, 1)
    out["geometry"] = dict(kind=meta["kind"], **info, R=Vv.R, d=Vv.D_O, e=Vv.E_PLATE)
    os.makedirs(OUT, exist_ok=True)
    json.dump(out, open(os.path.join(OUT, (out_name or name) + ".json"), "w"), separators=(",", ":"))
    return out


WIN = {"orifice": (-0.03, 0.10, 0.03), "trim": (-0.02, 0.10, 0.044)}


def run(names):
    if names and names[0] == "--wide":        # Figure 5: the trim and the outlet pipe to 0.30 m, where the vapour reaches
        for n in names[1:]:
            export(n, -0.01, 0.30, 600, 0.044, 70, out_name=n + "_wide"); print("exported", n + "_wide")
        return
    for n in names:
        kind = "trim" if "trim" in n else "orifice"
        x0, x1, rm = WIN[kind]
        export(n, x0, x1, 260, rm, 90 if kind == "trim" else 62)
        print("exported", n)


if __name__ == "__main__":
    run(sys.argv[1:])
