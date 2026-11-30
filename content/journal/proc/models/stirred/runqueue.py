"""Mesh (if needed) and run a list of cases one after another until each converges.
Usage: python3 runqueue.py <imp_level[_model]> ...   (cases are created with case.py if they do not exist)"""
import os, sys, time
import case as CASE, mesh as MESH, run as RUN

HERE = os.path.dirname(os.path.abspath(__file__))
for name in sys.argv[1:]:
    parts = name.split("_"); imp, level = parts[0], parts[1]; model = parts[2] if len(parts) > 2 else "kEpsilon"
    c = os.path.join(HERE, "cases", name)
    if not os.path.exists(os.path.join(c, "0")):
        CASE.make(imp, level, model); MESH.run(c, imp)
    t0 = time.time()
    while not RUN.main(c, 3600): pass
    print(name, "finished in", round(time.time() - t0), "s", flush=True)
