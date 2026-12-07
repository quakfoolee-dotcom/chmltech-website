"""How far the vapour reaches downstream at the end of each cavitating run (Chmltech Online Journal, Vol. 106, Issue 34).
Writes cases/<run>/reach.json: the largest x with vapour volume fraction above 0.1 (alpha.water < 0.9), in metres and in pipe
diameters past the restriction, against the p2 tap six diameters downstream. Needs the solved fields (not in the download).
Usage: python3 reach.py"""
import glob, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foamio as F, post, valve as Vv

for case in sorted(glob.glob(os.path.join(HERE, "cases", "cav*_*"))):
    st = os.path.join(case, "status.json")
    if not os.path.exists(st) or not json.load(open(st)).get("finished"): continue
    meta = json.load(open(os.path.join(case, "case.json"))); t = post.latest(case); m = F.Mesh(case)
    a, _ = F.read_field(case, t, "alpha.water", m); a = np.asarray(a)
    v = a < 0.9
    x = float(m.C[v, 0].max()) if v.any() else None
    out = dict(time=float(t), x_max=x, D_past_valve=(x - meta["valve_out"]) / Vv.D if x is not None else None, tap_D=6.0,
               past_tap=bool(x is not None and x > meta["valve_out"] + 6 * Vv.D))
    json.dump(out, open(os.path.join(case, "reach.json"), "w"), indent=1)
    print(os.path.basename(case), out)
