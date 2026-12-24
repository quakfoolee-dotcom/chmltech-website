"""Gas holdup, profiles and liquid circulation, averaged over the written times >= tavg. Usage: python3 post.py case"""
import json, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foamio as F, case as C
def post(name):
    d = f"{HERE}/cases/{name}"; o = json.load(open(d + "/case.json")); m = F.Mesh(d); y = m.C[:, 1]; Y = np.unique(np.round(y, 6)); lay = np.searchsorted(Y, np.round(y, 6)); V = np.bincount(lay, m.V); dy = Y[1] - Y[0]
    ts = sorted((t for t in os.listdir(d) if re.fullmatch(r"[\d.]+", t) and float(t) >= o["tavg"] - 1e-6), key=float); al, uw, eg, liq = [], [], [], []
    for t in ts:
        a, _ = F.read_field(d, t, "alpha.air", m); U, _ = F.read_field(d, t, "U.water", m); al.append(a); uw.append(U[:, 1])
        A = np.bincount(lay, a * m.V) / V; k = np.where(A > .6)[0]; k = k[Y[k] > .5 * o["H0"]][0]                    # froth height: first layer above 60% gas, interpolated
        h = np.interp(.6, [A[k - 1], A[k]], [Y[k - 1], Y[k]]); vol = np.cumsum(A * dy); hol = np.interp(h, Y + dy / 2, vol) / h; eg.append(hol); liq.append(((1 - a) * m.V).sum())
    a, u = np.mean(al, 0), np.mean(uw, 0); A0 = V[0] / dy; r = np.hypot(m.C[:, 0], m.C[:, 2]); band = np.abs(y - 2.5 * o["D"]) < .1 * o["D"]; b = np.linspace(0, o["D"] / 2 * 1.02, 8); ib = np.digitize(r[band], b)
    pr = lambda q: [float(np.average(q[band][ib == i], weights=m.V[band][ib == i])) if (ib == i).any() else None for i in range(1, len(b))]
    eg = np.array(eg); nb = 4; blk = [x.mean() for x in np.array_split(eg, nb)]
    R = dict(o, times=[ts[0], ts[-1], len(ts)], holdup=float(eg.mean()), holdup_sd=float(eg.std()), holdup_se=float(np.std(blk, ddof=1) / nb ** .5), blocks=[float(x) for x in blk], liquid=float(np.mean(liq) / (A0 * o["H0"])), liquid_end=float(liq[-1] / (A0 * o["H0"])),
             r=((b[1:] + b[:-1]) / 2).tolist(), a_r=pr(a), u_r=pr(u), u_max=float(u[band].max()), Hd=float(o["H0"] / (1 - eg.mean())))
    lg = open(d + "/log.solve").read(); R["cpu"] = float(re.findall(r"ExecutionTime = ([\d.]+)", lg)[-1]); R["steps"] = len(re.findall(r"\nTime = ", lg)); json.dump(R, open(d + "/post.json", "w")); return R
if __name__ == "__main__":
    r = post(sys.argv[1]); print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
