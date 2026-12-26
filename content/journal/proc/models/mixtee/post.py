"""Mean, RMS and spectrum of T* at the thermocouple positions of one time-resolved run, or the mean of a steady run. Usage: python3 post.py <case> [t0]"""
import json, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import exp as X
def les(name, t0):
    c = f"{HERE}/cases/{name}"; d = json.load(open(f"{c}/probes.json")); t = np.array(d["t"]); T = np.array(d["T"]); s = t >= t0; t, T = t[s], T[s]; h = len(t) // 2; m, r = T.mean(0), T.std(0); r1, r2 = T[:h].std(0), T[h:].std(0); m1, m2 = T[:h].mean(0), T[h:].mean(0); out = dict(name=name, t0=t0, t1=float(t[-1]), n=len(t), dt=float(np.median(np.diff(t))), pts=[])
    for i, (a, x) in enumerate(d["pos"]): out["pts"].append(dict(a=a, x=x, mean=float(m[i]), rms=float(r[i]), half=[float(r1[i]), float(r2[i])], mhalf=[float(m1[i]), float(m2[i])], lo=float(np.quantile(T[:, i], .001)), hi=float(np.quantile(T[:, i], .999)), em=X.MEAN[a].get(x), er=X.RMS[a].get(x)))
    from scipy.signal import welch
    ks = [i for i, (a, x) in enumerate(d["pos"]) if x == 2 and a in (90, 270)]; f = None; P = 0
    for i in ks: f, q = welch(T[:, i], fs=1 / out["dt"], nperseg=min(128, len(t))); P = P + q / len(ks)
    out["spec"] = dict(f=f.tolist(), P=P.tolist(), peak=float(f[1:][np.argmax(P[1:])]))
    k = ks[0]; n = int(6 / out["dt"]); out["trace"] = dict(t=(t[:n] - t[0]).round(4).tolist(), T=T[:n, k].round(4).tolist()); return out
def rans(name, last=1000):
    """Steady solver: mean over the saved iterations of the last `last` iterations, and how far the answer still wanders between them."""
    import foamio as F; from scipy.spatial import cKDTree
    c = f"{HERE}/cases/{name}"; m = F.Mesh(c); its = sorted(int(q) for q in os.listdir(c) if q.isdigit() and int(q) > 0); its = [i for i in its if i > its[-1] - last]; tr = cKDTree(m.C); D = .14; r = D / 2 - 1e-3; dirs = {0: (1, 0), 90: (0, 1), 180: (-1, 0), 270: (0, -1)}; o = dict(name=name, it=its[-1], cells=m.ncells, pts=[])
    P = [(x, a) for x in (2, 4, 6, 8, 10, 15) for a in dirs]; ii = [tr.query((x * D, r * dirs[a][0], r * dirs[a][1]))[1] for x, a in P]; S = []; Tm = 0; Um = 0
    for t in its: T = (F.read_field(c, str(t), "T", m)[0] - 292.15) / 17; U = F.read_field(c, str(t), "U", m)[0]; S.append(T[ii]); Tm = Tm + T / len(its); Um = Um + U / len(its)
    S = np.array(S)
    for j, (x, a) in enumerate(P): o["pts"].append(dict(a=a, x=x, mean=float(S[:, j].mean()), wander=float(np.ptp(S[:, j])), rms=0., em=X.MEAN[a].get(x), er=X.RMS[a].get(x)))
    q = abs(m.C[:, 0] - 1.6) < .01; o["mixed"] = float((Tm * Um[:, 0] * m.V)[q].sum() / (Um[:, 0] * m.V)[q].sum()); s = np.where((abs(m.C[:, 2]) < .0045) & (m.C[:, 0] < 1.6))[0]; np.savez_compressed(f"{c}/mid.npz", xyz=m.C[s].astype("f4"), T=Tm[s].astype("f4"), U=Um[s].astype("f4")); return o
def score(o):
    p = [q for q in o["pts"] if q["em"] is not None]; r = [q for q in o["pts"] if q["er"] is not None]; return dict(mean_mae=float(np.mean([abs(q["mean"] - q["em"]) for q in p])), rms_mae=float(np.mean([abs(q["rms"] - q["er"]) for q in r])), rms_bias=float(np.mean([q["rms"] - q["er"] for q in r])), n=len(p), nr=len(r))
if __name__ == "__main__":
    n = sys.argv[1]; o = les(n, float(sys.argv[2])) if len(sys.argv) > 2 else rans(n); o["score"] = score(o); json.dump(o, open(f"{HERE}/cases/{n}/post.json", "w")); print(n, o["score"], o.get("mixed"), o.get("n"), o.get("spec", {}).get("peak"))
    for q in o["pts"]: print(f"  x {q['x']:2d} a {q['a']:3d} mean {q['mean']:.3f} ({q['em']})  rms {q['rms']:.3f} ({q['er']})", np.round(q.get("half", []), 3))
