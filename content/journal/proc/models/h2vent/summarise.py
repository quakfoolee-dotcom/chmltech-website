"""Collect the enclosure results and the hand-method values into results.json. Usage: python3 summarise.py"""
import json, os
import hand, post, sweep
H = os.path.dirname(os.path.abspath(__file__)); C = {}
for n in sweep.C:
    d = f"{H}/cases/{n}"
    if not os.path.exists(d + "/post.json"): continue
    r = json.load(open(d + "/post.json"))      # written by sweep.py at the end of each case
    e = hand.EXP.get((round(r["h"], 2), round(r["ht"], 3)), {}).get(int(r["Q"])) if r["gas"] == "He" else None
    a = hand.layer(r["Q"], r["gas"], 0, r["ht"]); b = hand.layer(r["Q"], r["gas"], r["h"], r["ht"])
    C[n] = {k: r[k] for k in ("gas", "Q", "h", "ht", "lev", "model", "cells", "peak", "peak1", "peak2", "top", "h_int", "max_away", "vol_mean", "V4", "V1", "air_in", "out_ratio", "cpu", "times", "hist")}
    C[n].update(exp=sum(e) / 2 if e else None, floor=a[0], floor_z=a[1], height=b[0], height_z=b[1], height_flow=b[2]); print(n, "CFD %.2f" % r["peak"], "exp", C[n]["exp"], "floor %.2f height %.2f" % (a[0], b[0]), "bal %.3f" % r["out_ratio"])
P = []
for (h, ht), d in hand.EXP.items():
    for Q, e in d.items(): P.append(dict(h=h, ht=ht, Q=Q, exp=sum(e) / 2, floor=hand.layer(Q, h=0, ht=ht)[0], height=hand.layer(Q, h=h, ht=ht)[0]))
json.dump(dict(cases=C, parity=P), open(H + "/results.json", "w"), indent=1)
