"""Run the Issue 27 verification cases (cases.js) one after another, skipping any whose out/<case>.json exists.
Usage: python3 run.py [pattern ...] [--workers N]   (patterns are prefixes such as pois_ cav_ cyl_ stab_ mach_)"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]; workers = 1
if "--workers" in args: i = args.index("--workers"); workers = int(args[i + 1]); del args[i:i + 2]
cases = subprocess.run(["node", "cases.js", "--list"], cwd=HERE, capture_output=True, text=True, check=True).stdout.split()
todo = [c for c in cases if (not args or any(c.startswith(a) for a in args)) and not os.path.exists(os.path.join(HERE, "out", c + ".json"))]
print(f"{len(todo)} to run", flush=True)
def one(c):
    t = time.time(); r = subprocess.run(["node", "cases.js", c], cwd=HERE, capture_output=True, text=True)
    print(f"{c}: {'ok' if r.returncode == 0 else 'FAILED ' + r.stderr[-300:]} {time.time() - t:.0f} s", flush=True)
with ThreadPoolExecutor(workers) as ex: list(ex.map(one, todo))
