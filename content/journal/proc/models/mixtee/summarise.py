"""Collect the tee runs, the benchmark data and the hand checks into results.json. Usage: python3 summarise.py <steady> <coarse LES> <t0> <fine LES> <t0> <time-marching averaged model> <t0> <the same on the finer mesh> <t0> <iterated averaged model on the finer mesh>"""
import json, os, sys
import numpy as np
import hand as H, post, foamio as F
HERE = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[1:]; out = {}
out["steady"] = post.rans(a[0]); out["steady_fine"] = post.rans(a[9])
for k, n, t0 in (("coarse", a[1], float(a[2])), ("fine", a[3], float(a[4])), ("urans", a[5], float(a[6])), ("urans_fine", a[7], float(a[8]))):
    o = post.les(n, t0); m = F.Mesh(f"{HERE}/cases/{n}"); o["cells"] = m.ncells; o["case"] = json.load(open(f"{HERE}/cases/{n}/case.json")); out[k] = o; z = np.load(f"{HERE}/cases/{n}/mean.npz"); X = m.C; q = abs(X[:, 0] - 1.6) < .01; out[k]["mixed"] = float((z["mean"] * z["U"][:, 0] * m.V)[q].sum() / (z["U"][:, 0] * m.V)[q].sum())
    # wall band 1 mm from the wall: largest RMS anywhere and where
    from collections import OrderedDict
    r = np.hypot(X[:, 1], X[:, 2]); w = (r > .0675) & (X[:, 0] > .03) & (X[:, 0] < 2.1); i = np.where(w)[0][np.argmax(z["rms"][w])]; out[k]["peak"] = dict(rms=float(z["rms"][i]), x=float(X[i, 0] / .14), ang=float(np.degrees(np.arctan2(abs(X[i, 2]), X[i, 1]))))
    L = open(f"{HERE}/cases/{n}/log").read(); out[k]["cpu"] = float(L.rsplit("ExecutionTime = ", 1)[1].split()[0]); out[k]["steps"] = L.count("\nTime = ")
for k in out: out[k]["score"] = post.score(out[k])
h = H.film(); fs = np.logspace(-2, 1.3, 40)
out["hand"] = dict(mixed=H.mixed(), M=H.momentum_ratio(), Um=H.UM, h=h, h5=H.film(U=5 * H.UM), f=fs.tolist(), ss=[H.pass_ratio(f, h) for f in fs], cs=[H.pass_ratio(f, h, "carbon") for f in fs], ss5=[H.pass_ratio(f, H.film(U=5 * H.UM)) for f in fs], at={s: {str(f): H.pass_ratio(f, h, s) for f in (.1, .3, 1, 3.5)} for s in H.STEELS}, at5={s: {str(f): H.pass_ratio(f, H.film(U=5 * H.UM), s) for f in (.1, .3, 1, 3.5)} for s in H.STEELS}, mpa={s: H.stress(1, s) / 1e6 for s in H.STEELS})
json.dump(out, open(f"{HERE}/results.json", "w"), indent=0)
for k in ("steady", "steady_fine", "urans", "urans_fine", "coarse", "fine"): print(k, out[k]["cells"], out[k]["score"], out[k].get("mixed"), out[k].get("peak"), out[k].get("cpu"), out[k].get("spec", {}).get("peak"))
