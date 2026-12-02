"""Run several jacket cases one after another, each to convergence (resumable). Usage: python3 runqueue.py name1 name2 ..."""
import os, sys, subprocess, json
HERE = os.path.dirname(os.path.abspath(__file__))
for name in sys.argv[1:]:
    case = os.path.join(HERE, "cases", name)
    st = os.path.join(case, "status.json")
    if os.path.exists(st) and json.load(open(st)).get("converged"): continue
    if not os.path.exists(os.path.join(case, "case.json")):
        parts = name.split("_")
        subprocess.run([sys.executable, os.path.join(HERE, "case.py")] + parts, check=True)
    subprocess.run([sys.executable, os.path.join(HERE, "run.py"), case, "1e9"], check=True)
