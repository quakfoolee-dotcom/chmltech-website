"""Collect the solved cases, the measured data and the hand model into results.json. Usage: python3 summarise.py"""
import glob, json, os
import numpy as np
import hand as H
HERE = os.path.dirname(os.path.abspath(__file__)); C = {}
ERR = {"b13": [.006, .006, .007, .008, .008], "b26": [.005, .006, .007, .007, .008], "b39": [.005, .006, .006, .007, .007]}   # half-widths as published for each port (0.005 to 0.008)
DISC = {"b13": [.155, .179, .202, .221, .243], "b26": [.154, .179, .202, .222, .243], "b39": [.154, .179, .202, .222, .243]}      # the source's own one-dimensional model
EXP = {"b13": ([.159, .178, .199, .223, .241], 13200), "b26": ([.159, .181, .200, .221, .239], 26000), "b39": ([.158, .180, .201, .221, .240], 39200)}      # Tomor & Kristof (2016), orifice measurements
SRC = {"b13": [.157, .177, .198, .222, .246], "b26": [.155, .177, .199, .223, .246], "b39": [.155, .176, .200, .223, .246]}                              # their CFD
for f in sorted(glob.glob(f"{HERE}/cases/*/post.json")):
    o = json.load(open(f)); n = o["name"]; h = None
    if not o["taper"]:
        s, P = H.solve(d=o["d"], D=o["D"], n=int(o["n"]), L1=o["L1"], L2=o["L2"], U=o["U"], detail=True); h = dict(share=s.tolist(), spread=H.spread(s), p1=P / (.5 * H.RHO * o["U"] ** 2)); c, Q = H.solve(d=o["d"], D=o["D"], n=int(o["n"]), L1=o["L1"], L2=o["L2"], U=o["U"], detail=True, **H.CFD_FIT); h.update(cshare=c.tolist(), cspread=H.spread(c), cp1=Q / (.5 * H.RHO * o["U"] ** 2))
    AR = o["n"] * (o["d"] / o["D"]) ** 2; hist = list(o["hist"].values()); C[n] = dict(o, AR=AR, hand=h, rule=H.quick(AR), zeta=[float(np.interp(100 + 60 * i - o["d"] / 2 - 4, o["x"], o["cp"]) / (o["share"][i] * (o["D"] / o["d"]) ** 2) ** 2) for i in range(int(o["n"]))], ratio=[float((1 - sum(o["share"][:i])) / (o["share"][i] * (o["D"] / o["d"]) ** 2)) for i in range(int(o["n"]))], dspread=float(H.spread(np.array(hist[-1])) - H.spread(np.array(hist[-2]))), settle=float(np.abs(np.array(hist[-1]) - hist[-2]).max()), cp1=o["cp"][int(np.argmin(abs(np.array(o["x"]) - 85)))])
    if n in EXP: e = EXP[n]; C[n].update(exp=e[0], Re=e[1], unc=ERR[n], disc=DISC[n], disc_err=float(np.abs(np.array(DISC[n]) - e[0]).max()), cerr=float(np.abs(np.array(h["cshare"]) - e[0]).max()), src=SRC[n], exp_spread=H.spread(np.array(e[0])), err=float(np.abs(np.array(o["share"]) - e[0]).max()), src_err=float(np.abs(np.array(SRC[n]) - e[0]).max()), hand_err=float(np.abs(np.array(h["share"]) - e[0]).max()))
AR = np.linspace(.1, 2, 60); sweep = {}
for k, kw in (("n5", dict(n=5)), ("n10", dict(n=10)), ("n20", dict(n=20))): sweep[k] = [H.spread(H.solve(d=float(20 * np.sqrt(a / kw["n"])), **kw)) for a in AR]
csweep = {k: [H.spread(H.solve(d=float(20 * np.sqrt(a / kw["n"])), **kw, **H.CFD_FIT)) for a in AR] for k, kw in (("n5", dict(n=5)), ("n10", dict(n=10)))}
tw = {str(L): [float(x) for x in (lambda s: (H.spread(s), s[0], s[-1]))(H.solve(d=10., D=50., n=12, L1=float(L), L2=12.5, U=10., **H.CFD_FIT))] for L in (100, 250, 500, 1000, 1500, 2500)}; tp = {str(L): float(H.solve(d=10., D=50., n=12, L1=float(L), L2=12.5, U=10., detail=True, **H.CFD_FIT)[1]) for L in (100, 500, 2500)}
fr = {str(n): [H.spread(H.solve(d=20 * np.sqrt(a / n), n=n, L1=L, **H.CFD_FIT)) for a in (.3, .6, 1.) for L in (60, 200, 600)] for n in (5, 10, 20)}
json.dump(dict(cases=C, AR=AR.tolist(), sweep=sweep, friction=fr, csweep=csweep, twelve=tw, twelve_p=tp, fit=H.CFD_FIT, limit={str(t): H.limit(t) for t in (.05, .1, .2)}), open(f"{HERE}/results.json", "w"), indent=0)
for n, o in C.items(): print(f"{n:7s} AR {o['AR']:.3f} cells {o['cells']:7d} CFD {o['spread']:.3f} hand {o['hand']['spread'] if o['hand'] else float('nan'):.3f} rule {o['rule']:.3f} settle {o['settle']:.4f} cp1 {o['cp1']:.2f} hp1 {o['hand']['p1'] if o['hand'] else 0:.2f} total {o['total']:.4f} |", np.round(o["share"], 3))
print(fr)
