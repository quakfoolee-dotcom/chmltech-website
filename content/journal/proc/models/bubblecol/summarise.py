"""Collect the bubble column results into results.json. Usage: python3 summarise.py"""
import json, os
import hand, sweep
H = os.path.dirname(os.path.abspath(__file__)); C = {}
for k in sweep.C:
    p = f"{H}/cases/{k}/post.json"
    if os.path.exists(p):
        o = json.load(open(p)); C[k] = {q: o[q] for q in ("U", "n", "d", "lev", "td", "dx", "cells", "holdup", "holdup_sd", "holdup_se", "blocks", "liquid", "liquid_end", "u_max", "u_r", "a_r", "Hd", "cpu", "steps", "dt")}; e = hand.EXP[round(o["U"], 2)]; C[k]["exp"] = e; C[k]["err"] = o["holdup"] / e - 1; print(k, "holdup %.3f exp %.3f err %+.0f%% umax %.2f drift %s" % (o["holdup"], e, 100 * C[k]["err"], o["u_max"], [round(b, 3) for b in o["blocks"]]))
import foamio as F
for k in sweep.C:                     # columns that overflowed: no froth level inside the 3.58 m model, liquid lost at the top
    d = f"{H}/cases/{k}"; q = d + "/final.json"         # liquid left at 40 s ÷ liquid at the start; kept in the package so the 40 s fields are not needed
    if os.path.exists(d + "/40/alpha.air"):
        o = json.load(open(d + "/case.json")); m = F.Mesh(d); a, _ = F.read_field(d, "40", "alpha.air", m); json.dump(dict(liquid_end=float(((1 - a) * m.V).sum() / (m.V.sum() / o["Htot"] * o["H0"]))), open(q, "w"))
    if not os.path.exists(q): continue
    o = json.load(open(d + "/case.json")); liq = json.load(open(q))["liquid_end"]
    if liq < .97: C[k] = {q_: o[q_] for q_ in ("U", "n", "d", "lev", "td", "dx", "cells")}; C[k].update(overflow=True, liquid_end=liq, exp=hand.EXP[round(o["U"], 2)]); print(k, "OVERFLOW, liquid left %.2f" % liq)
json.dump(dict(cases=C, exp=hand.EXP, corr={n: {U: f(U) for U in hand.EXP} for n, f in hand.CORR.items()}, vt={str(d): hand.tomiyama_vt(d) for d in (.005, .0065, .008)}, driftless={n: {U: hand.driftless(U, n=n) for U in hand.EXP} for n in (0, 2, 4)}), open(H + "/results.json", "w"), indent=1)
