"""Pressure drop (inlet duct to the wall of the exit pipe 0.5D above the roof, where Hoekstra's tap was, and to the uniform-pressure outlet), profiles at the three measurement planes and core position from the saved fields of one case, averaged over the saved times >= t0.
Usage: python3 post.py <name> [t0]"""
import json, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foamio as F, mesh as M
from scipy.spatial import cKDTree
PL = {"1": 3.25 * M.D, "2": 2.0 * M.D, "3": 1.5 * M.D}; LDA = json.load(open(f"{HERE}/lda.json"))
def times(c): return sorted((x for x in os.listdir(c) if re.fullmatch(r"[\d.]+(e-\d+)?", x) and float(x) > 0), key=float)
def taps(m):
    """Returns f(p): static pressure on the wall of the exit pipe at z = 4.5D, interpolated between cell layers, averaged around the pipe."""
    f = m.patch("finder"); w = m.patch("walls"); fc = np.r_[f, w]; own = m.owner[fc]; C = m.C[own]; s = (np.hypot(C[:, 0], C[:, 1]) < .25 * M.D) & (C[:, 2] > 4.05 * M.D); own = own[s]; z = np.round(m.C[own, 2], 5); Z = np.unique(z)
    return lambda p: float(np.interp(4.5 * M.D, Z, [p[own[z == q]].mean() for q in Z]))
def run(name, t0=0.):
    c = f"{HERE}/cases/{name}"; meta = json.load(open(f"{c}/case.json")); m = F.Mesh(c); T = [t for t in times(c) if float(t) >= t0]; U0 = meta["U"]; i = m.patch("inlet"); A = np.abs(m.Sf[i][:, 0]); tap = taps(m); dp = []; do = []; Us = 0; ps = 0
    for t in T:
        p, pb = F.read_field(c, t, "p", m); U, _ = F.read_field(c, t, "U", m); pi = pb.get("inlet"); pi = p[m.owner[i]] if pi is None else pi; q_ = (pi * A).sum() / A.sum(); do.append(float(1.2 * q_)); dp.append(float(1.2 * (q_ - tap(p)))); Us = Us + U; ps = ps + p
    U, p = Us / len(T), ps / len(T); C = m.C; r = np.hypot(C[:, 0], C[:, 1]); th = np.arctan2(C[:, 1], C[:, 0]); ut = -(-U[:, 0] * C[:, 1] + U[:, 1] * C[:, 0]) / np.maximum(r, 1e-9); out = dict(meta=meta, times=T, dp_hist=dp, dp=float(np.mean(dp)), dp_out=float(np.mean(do)), dp_out_hist=do, planes={})
    for k, z in PL.items():      # azimuthal average in radial bins, slab two cells thick
        s = abs(C[:, 2] - z) < .011; b = np.arange(0, 1.0, .04) * M.R; j = np.digitize(r[s], b); V = m.V[s]; rr = []; ta = []; ax = []
        for q in range(1, len(b) + 1):
            h = j == q
            if h.sum() > 3: rr.append(float((r[s][h] * V[h]).sum() / V[h].sum() / M.R)); ta.append(float((ut[s][h] * V[h]).sum() / V[h].sum() / U0)); ax.append(float((U[s, 2][h] * V[h]).sum() / V[h].sum() / U0))
        e = {}
        for q, y in (("t", ta), ("a", ax)):
            L = np.array(LDA[q + k]); v = np.interp(abs(L[:, 0]), rr, y) * (np.sign(L[:, 0]) if q == "t" else 1); e[q] = float(np.sqrt(np.mean((v - L[:, 1]) ** 2)))
        out["planes"][k] = dict(r=rr, ut=ta, uz=ax, rms_t=e["t"], rms_a=e["a"], ut_max=max(ta), r_max=rr[int(np.argmax(ta))])
    json.dump(out, open(f"{c}/post.json", "w")); return out
if __name__ == "__main__":
    o = run(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 0.); print(sys.argv[1], "dp", round(o["dp"], 1), np.round(o["dp_hist"], 0)); [print("  plane", k, "ut_max %.2f at r/R %.2f  uz_axis %.2f  rms %.2f %.2f" % (v["ut_max"], v["r_max"], v["uz"][0], v["rms_t"], v["rms_a"])) for k, v in o["planes"].items()]
