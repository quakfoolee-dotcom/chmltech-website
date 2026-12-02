"""Export compact solved fields of the jacket cases (Chmltech Online Journal, Vol. 106, Issue 26).

Usage: python3 export.py <case> <out.json>
Straight channels (plain, halfpipe): the cross-section sampled on a regular grid: speed (m/s), temperature theta
(0 at the heated wall, normalised to the bulk value 1) and the local heat transfer coefficient along the heated wall.
Dimple cell: the mid-gap plane (speed and the in-plane velocity, x across and z along the flow) and the local heat
transfer coefficient map on the vessel wall. Arrays are row-major [j][i] with i along the first axis named in "axes";
NaN cells (outside the fluid, or inside a weld post) are written as null. These are the fields the reactor jacket
post's 3D model can use in place of its schematic flow.
"""
import json, math, os, sys
import numpy as np
from scipy.interpolate import griddata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import foamio as F, thermal as TH, jacket as J, post as P


def grid(pts, vals, xs, ys, mask):
    X, Y = np.meshgrid(xs, ys)
    out = griddata(pts, vals, (X, Y), method="linear")
    near = griddata(pts, vals, (X, Y), method="nearest")
    out = np.where(np.isnan(out), near, out)
    out[~mask(X, Y)] = np.nan
    return out


def rnd(a, d):
    return [[None if not np.isfinite(v) else round(float(v), d) for v in row] for row in a]


def main(case, out):
    meta = json.load(open(os.path.join(case, "case.json")))
    t = P.latest(case)
    r = TH.solve(case, t, J.NU, J.PR, J.PRT, meta["heated"], cyclic_pairs=[tuple(c) for c in meta.get("cyclic_pairs", [])])
    mesh = r["mesh"]; theta = r["theta"] / r["theta_bulk_outlet"]
    U, _ = F.read_field(case, t, "U", mesh)
    sp = np.linalg.norm(U, axis=1)
    h_scale = J.RHO * J.CPW
    fam = meta["family"]
    res = dict(family=fam, case=os.path.basename(case), ub=meta["ub"], dh=meta["dh"], units=dict(speed="m/s", h="W/m2.K", length="m"))
    if fam in ("plain", "halfpipe", "pipe"):
        z = mesh.C[:, 2]; z0 = np.min(z); lay = np.abs(z - z0) < 1e-9
        pts = mesh.C[lay][:, :2]
        if fam == "plain":
            W, G = J.PJ_PITCH, J.PJ_GAP
            xs, ys = np.linspace(0, W, 104), np.linspace(0, G, 21)
            mask = lambda X, Y: np.ones_like(X, bool)
            res["axes"] = ["x across the channel (baffle to baffle)", "y across the gap (0 = vessel wall)"]
        else:
            R = J.HP_R
            xs, ys = np.linspace(-R, R, 81), np.linspace(0, R, 41)
            mask = lambda X, Y: X ** 2 + Y ** 2 <= R ** 2 * 1.0001
            res["axes"] = ["x across the flat (vessel) side", "y up from the vessel wall"]
        res["x"] = [round(float(v), 5) for v in xs]; res["y"] = [round(float(v), 5) for v in ys]
        res["speed"] = rnd(grid(pts, sp[lay], xs, ys, mask), 3)
        res["theta"] = rnd(grid(pts, theta[lay], xs, ys, mask), 3)
        # local h along the heated wall (first layer of faces), sorted by x
        fw, Pw, Dw, dw = r["wall_info"][meta["heated"][0]]
        sel = np.abs(mesh.Cf[fw, 2] - mesh.Cf[fw, 2].min()) < 1e-9
        xw = mesh.Cf[fw[sel], 0]; hw = h_scale * (Dw[sel] * r["theta"][Pw[sel]]) / mesh.magSf[fw[sel]] / r["theta_bulk_outlet"]
        o = np.argsort(xw)
        res["wall_x"] = [round(float(v), 5) for v in xw[o]]; res["wall_h"] = [round(float(v), 1) for v in hw[o]]
    else:   # dimple: x across, y gap, z along
        W, Lc, G = meta["width"], meta["L"], meta["gap"]
        cy = mesh.C[:, 1]
        ymid = cy[np.argmin(np.abs(cy - G / 2))]
        lay = np.abs(cy - ymid) < 1e-9
        pts = mesh.C[lay][:, [0, 2]]
        xs, zs = np.linspace(0, W, 70), np.linspace(0, Lc, 81)
        posts = meta["posts"]; rr = meta["post_r"]
        mask = lambda X, Z: np.all([(X - px) ** 2 + (Z - pz) ** 2 > rr ** 2 for px, pz in posts], axis=0)
        res["axes"] = ["x across the flow", "z along the flow"]
        res["x"] = [round(float(v), 5) for v in xs]; res["z"] = [round(float(v), 5) for v in zs]
        res["posts"] = posts; res["post_r"] = rr; res["gap"] = G
        res["speed"] = rnd(grid(pts, sp[lay], xs, zs, mask), 3)
        res["ux"] = rnd(grid(pts, U[lay, 0], xs, zs, mask), 3)
        res["uz"] = rnd(grid(pts, U[lay, 2], xs, zs, mask), 3)
        fw, Pw, Dw, dw = r["wall_info"]["vessel"]
        hw = h_scale * (Dw * r["theta"][Pw]) / mesh.magSf[fw] / r["theta_bulk_outlet"]
        res["wall_h"] = rnd(grid(mesh.Cf[fw][:, [0, 2]], hw, xs, zs, mask), 0)
    json.dump(res, open(out, "w"), separators=(",", ":"))
    return res


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
    print(sys.argv[2], os.path.getsize(sys.argv[2]))
