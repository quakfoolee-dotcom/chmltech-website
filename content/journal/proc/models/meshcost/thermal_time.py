"""Time the temperature solve (the Issue 26 periodic fully developed eigen-solve) once on each converged half-pipe case,
so the cost tables can show it beside the flow solver's CPU time. Writes cases/<name>/thermal_time.json.
Usage: python3 thermal_time.py hp_L0 hp_L1 ..."""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "jacket"))
import post as P

for nm in sys.argv[1:]:
    d = os.path.join(HERE, "cases", nm)
    out = os.path.join(d, "thermal_time.json")
    if os.path.exists(out): continue
    meta = json.load(open(os.path.join(d, "case.json")))
    t = P.latest(d)
    c0, w0 = time.process_time(), time.time()
    r, _ = P.heat(d, t, meta)
    json.dump(dict(cpu_s=round(time.process_time() - c0, 2), wall_s=round(time.time() - w0, 2), h=r["h"]), open(out, "w"), indent=1)
    print(nm, open(out).read().replace("\n", " "), flush=True)
