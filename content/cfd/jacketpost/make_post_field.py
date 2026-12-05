"""Build the compact solved-jacket field for the reactor jacket post's 3D model (site V5.97).

Reads the solved fields that Journal Vol. 106, Issue 26 exported (assets/data/cfd/jacket/{plain,halfpipe,dimple}.json)
and the paper's results (content/journal/proc/models/jacket/results.json), rounds the fields to what a picture needs,
and writes assets/data/cfd/jacket/post/jacket.json. The post's model loads it when the figure nears the screen.

Run from the repository root:  python3 content/cfd/jacketpost/make_post_field.py
"""
import json, math, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SRC = os.path.join(ROOT, "assets", "data", "cfd", "jacket")
RES = json.load(open(os.path.join(ROOT, "content", "journal", "proc", "models", "jacket", "results.json"), encoding="utf-8"))
OUT = os.path.join(SRC, "post", "jacket.json")
PAPER = "heat-transfer-in-plain-dimple-and-half-pipe-jackets-cfd-against-the-correlations"


def rnd(v, nd):
    """Round a nested list; NaN and None stay null."""
    if isinstance(v, list):
        return [rnd(x, nd) for x in v]
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return None
    r = round(v, nd)
    return int(r) if nd == 0 else r


def every2(n):
    """Every other index, always keeping the last so the periodic cell keeps its full size."""
    ix = list(range(0, n, 2))
    return ix if ix[-1] == n - 1 else ix + [n - 1]


def sub(grid, jx, ix):
    return [[grid[j][i] for i in ix] for j in jx]


def duty(key):
    d = RES["duty"][key]
    return {k: round(d[k], 4) for k in ("h_cfd", "h_post", "u_cfd", "u_post", "q_cfd", "q_post", "v", "v_post")}


out = {
    "source": "Journal Vol. 106, Issue 26 (OpenFOAM v1912, steady RANS, k-omega SST to the wall; periodic sections)",
    "paper": "post/" + PAPER,
    "flow_m3h": round(RES["post"]["W_FLOW"], 2),
    "note": ("Straight channels: cross-section grid, speed in m/s and theta (0 at the heated wall, 1 for the bulk), "
             "local h along the heated wall (W/m2.K). Dimple: mid-gap plane, x across and z along the flow, speed, ux, uz "
             "(m/s) and the local h map on the vessel wall. Arrays row-major [j][i]; null outside the fluid."),
    "types": {},
}
for key in ("plain", "dimple", "halfpipe"):
    d = json.load(open(os.path.join(SRC, key + ".json"), encoding="utf-8"))
    t = {"family": d["family"], "case": d["case"], "ub": round(d["ub"], 4), "dh": round(d["dh"], 5), "cfd": duty(key),
         "x": rnd(d["x"], 5)}
    if key == "dimple":   # half the grid in each direction: plenty for the inset, a quarter of the bytes
        ix, jz = every2(len(d["x"])), every2(len(d["z"]))
        t.update(x=rnd([d["x"][i] for i in ix], 5), z=rnd([d["z"][j] for j in jz], 5), posts=rnd(d["posts"], 5),
                 post_r=d["post_r"], gap=d["gap"], speed=rnd(sub(d["speed"], jz, ix), 3), ux=rnd(sub(d["ux"], jz, ix), 3),
                 uz=rnd(sub(d["uz"], jz, ix), 3), wall_h=rnd(sub(d["wall_h"], jz, ix), 0))
    else:
        t.update(y=rnd(d["y"], 5), speed=rnd(d["speed"], 3), theta=rnd(d["theta"], 3),
                 wall_x=rnd(d["wall_x"], 5), wall_h=rnd(d["wall_h"], 0))
    out["types"][key] = t

os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(out, open(OUT, "w", encoding="utf-8"), separators=(",", ":"))
print("wrote", os.path.relpath(OUT, ROOT), os.path.getsize(OUT), "bytes")
for k, t in out["types"].items():
    print(k, "ub", t["ub"], "h", round(t["cfd"]["h_cfd"]), "U", round(t["cfd"]["u_cfd"]), "Q", round(t["cfd"]["q_cfd"], 1))
