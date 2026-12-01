"""Solved flow field for the agitator post's 3D model (V5.94).

Reads the solved fields of Journal Vol. 106, Issue 24 (assets/data/cfd/stirred/{pbt,hydrofoil,rushton}.json, written by
content/journal/proc/models/stirred/export.py) and the paper's results (content/journal/proc/models/stirred/results.json)
and writes assets/data/cfd/stirred/post/agitator.json, which assets/js/ag3d.js loads when the model scrolls into view.

What it writes, per impeller, at the solved speed of 84 rpm:
- the r-z field on the paper's 48 x 48 plane grid: ur (outward), uz (up) and ut (round the shaft), each the average of
  the plane through a baffle and the plane midway between baffles, so the model's single cut stands for the tank;
- streamlines: contours of the Stokes stream function of that averaged meridional flow,
  psi(r, z) = integral from 0 to r of r' uz(r', z) dr', resampled to 73 points, closed, ordered in the direction of flow,
  each with its mean meridional speed (m/s);
- the paper's numbers the post quotes alongside its own (power and pumping numbers, power at 84 rpm, speed for equal
  power, cell count).
Run from the repo root: python3 content/cfd/agitator/make_post_field.py
"""
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SRC = os.path.join(ROOT, "assets", "data", "cfd", "stirred")
RES = os.path.join(ROOT, "content", "journal", "proc", "models", "stirred", "results.json")
OUT = os.path.join(SRC, "post", "agitator.json")
ORDER = ["pbt", "hydrofoil", "rushton"]          # the post's impeller buttons 0, 1 and 2 (3, the anchor, was not solved)
NLP = 72                                         # the model draws each loop with NLP + 1 points
TANK = {}
LEVELS = {"pbt": [0.25, 0.5, 0.72, 0.9], "hydrofoil": [0.25, 0.5, 0.72, 0.9], "rushton": [0.3, 0.6, 0.85]}


def avg(d, k):
    return (np.array(d["planes"]["baffle"][k]) + np.array(d["planes"]["midway"][k])) / 2.0   # [r][z]


def interp(r, z, f, rr, zz):
    """Bilinear interpolation of f[r][z] at points (rr, zz)."""
    i = np.clip(np.searchsorted(r, rr) - 1, 0, len(r) - 2); j = np.clip(np.searchsorted(z, zz) - 1, 0, len(z) - 2)
    a = np.clip((rr - r[i]) / (r[i + 1] - r[i]), 0, 1); b = np.clip((zz - z[j]) / (z[j + 1] - z[j]), 0, 1)
    return (f[i, j] * (1 - a) * (1 - b) + f[i + 1, j] * a * (1 - b) + f[i, j + 1] * (1 - a) * b + f[i + 1, j + 1] * a * b)


def resample(p, n):
    p = np.vstack([p, p[:1]]); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, s[-1], n + 1)
    return np.column_stack([np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])]), s[-1]


def loops(name, r, z, ur, uz):
    psi = np.zeros_like(uz)                      # psi[r][z], trapezoidal from the axis (uz taken constant inside r[0])
    psi[0] = 0.5 * r[0] ** 2 * uz[0]
    for i in range(1, len(r)):
        psi[i] = psi[i - 1] + 0.5 * (r[i] * uz[i] + r[i - 1] * uz[i - 1]) * (r[i] - r[i - 1])
    # psi is zero on the axis, the wall, the bottom and the surface (no flow through them): pad the grid with those
    # boundaries so the outer streamlines close
    T, H = TANK["T"], TANK["H"]
    rp = np.concatenate([[0.0], r, [T / 2]]); zp = np.concatenate([[0.0], z, [H]])
    psi = np.pad(psi, 1, constant_values=0.0)
    r, z = rp, zp
    ur = np.pad(ur, 1, constant_values=0.0); uz = np.pad(uz, 1, constant_values=0.0)
    out = []
    for sgn in (1, -1):
        ext = (psi * sgn).max()
        if ext <= 1e-6 * np.abs(psi).max():
            continue
        cs = plt.contour(r, z, (psi * sgn).T, levels=[f * ext for f in LEVELS[name]])
        for lev, segs in zip(LEVELS[name], cs.allsegs):
            for seg in segs:
                if len(seg) < 12 or np.hypot(*(seg[0] - seg[-1])) > 0.05:      # keep closed loops only
                    continue
                if np.ptp(seg[:, 0]) < 0.08 or np.ptp(seg[:, 1]) < 0.08:         # drop slivers along the wall (padding)
                    continue
                p, total = resample(seg[:-1] if np.allclose(seg[0], seg[-1]) else seg, NLP)
                # order the points in the direction of the flow
                mid = p[:-1] + 0.5 * np.diff(p, axis=0); tng = np.diff(p, axis=0)
                vr = interp(r, z, ur, mid[:, 0], mid[:, 1]); vz = interp(r, z, uz, mid[:, 0], mid[:, 1])
                if np.sum(vr * tng[:, 0] + vz * tng[:, 1]) < 0:
                    p = p[::-1]
                vmean = float(np.mean(np.hypot(vr, vz)))
                out.append({"lev": lev, "sign": sgn, "v": round(vmean, 3), "len": round(float(total), 3),
                            "p": [[round(float(a), 3), round(float(b), 3)] for a, b in p]})
        plt.close("all")
    out.sort(key=lambda L: (-L["sign"], L["lev"]))
    return out, float(np.abs(psi).max())


def main():
    res = json.load(open(RES))
    data = {"source": "Journal Vol. 106, Issue 24 (steady MRF, standard k-epsilon, OpenFOAM v1912)",
            "paper": "post/cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers",
            "rpm": None, "units": "m/s at the solved speed; scale linearly with speed",
            "field": "average of the plane through a baffle and the plane midway between baffles; arrays [r][z]",
            "imp": []}
    for name in ORDER:
        d = json.load(open(os.path.join(SRC, name + ".json")))
        r = np.array(d["plane_grid"]["r"]); z = np.array(d["plane_grid"]["z"])
        ur, uz, ut = avg(d, "ur"), avg(d, "uz"), avg(d, "ut")
        TANK.update(d["tank"])
        L, psimax = loops(name, r, z, ur, uz)
        data["rpm"] = d["rpm"]
        c, du, run = res["comparison"][name], res["duty"][name], res["runs"][name]
        data["imp"].append({
            "name": d["name"], "r": [round(float(v), 4) for v in r], "z": [round(float(v), 4) for v in z],
            "ur": np.round(ur, 2).tolist(), "uz": np.round(uz, 2).tolist(), "ut": np.round(ut, 2).tolist(),
            "loops": L, "psi_max": round(psimax, 4),
            "cfd": {"Np": round(c["Np_torque"], 3), "Np_post": c["Np_post"], "Nq": round(c["Nq_cfd"], 3), "Nq_post": c["Nq_post"],
                    "P84_kW": round(du["P84_kW"], 3), "P84_post_kW": round(du["P84_post_kW"], 3),
                    "rpm_equal_power": round(du["rpm_equal_power"], 1), "cells": run["cells"], "sector_deg": run["sector_deg"]}})
        print(f"{name}: {len(L)} loops, max |u| {np.max(np.hypot(ur, uz)):.2f} m/s, Np {c['Np_torque']:.3f}, Nq {c['Nq_cfd']:.3f}")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, separators=(",", ":"))
    print(OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
