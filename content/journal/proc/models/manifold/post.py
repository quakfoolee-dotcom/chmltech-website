"""Port flow shares, header static pressure and jet angle from a solved case. The share of a port is the sum of the solver's own face fluxes across
a staircase of faces at mid-length of that port, so it is exactly conservative. Usage: python3 post.py <name>"""
import json, os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foamio as F
def times(c): return sorted((t for t in os.listdir(c) if t.replace(".", "").isdigit() and t != "0"), key=float)
def shares(c, o, m, t):
    phi = np.asarray(F.read_surface(c, t, "phi", m)); C = m.C * 1e3; n = m.nint; a, b = m.owner[:n], m.neigh[:n]; ym = -(o["D"] / 2 + .5 * o["L2"]); q = []
    for x in o["xp"]:
        ins = (abs(C[:, 0] - x) < o["d"] * .75); up = C[:, 1] > ym; s = ins[a] & ins[b]
        q.append(float((phi[:n] * (s & up[a] & ~up[b])).sum() - (phi[:n] * (s & ~up[a] & up[b])).sum()))
    return np.array(q)
def run(name):
    c = f"{HERE}/cases/{name}"; o = json.load(open(f"{c}/case.json")); m = F.Mesh(c); T = times(c); Q0 = o["U"] * math.pi * (o["D"] * 1e-3) ** 2 / 8
    hist = {t: (shares(c, o, m, t) / Q0).round(5).tolist() for t in T}; t = T[-1]; s = np.array(hist[t]); p, _ = F.read_field(c, t, "p", m); U, _ = F.read_field(c, t, "U", m); C = m.C * 1e3; R = o["D"] / 2
    q = .5 * o["U"] ** 2; xs = np.arange(5, o["X"] - 1, 5.); cp = []
    for x in xs:
        k = (abs(C[:, 0] - x) < 1.6) & (np.hypot(C[:, 1], C[:, 2]) < R); cp.append(float((p[k] * m.V[k]).sum() / m.V[k].sum() / q))
    out = dict(name=name, cells=len(C), share=s.tolist(), total=float(s.sum()), hist=hist, x=xs.tolist(), cp=cp, U=o["U"], d=o["d"], D=o["D"], n=o["n"], L1=o["L1"], L2=o["L2"], taper=o["taper"], lev=o["lev"], end=o["end"], spread=float((s.max() - s.min()) / s.mean()))
    json.dump(out, open(f"{c}/post.json", "w")); return out
if __name__ == "__main__":
    for n in sys.argv[1:]:
        r = run(n); print(n, r["cells"], np.round(r["share"], 4), "sum %.4f spread %.3f" % (r["total"], r["spread"])); [print("   ", k, np.round(v, 4)) for k, v in r["hist"].items()]
