"""Resolved flow through touching spheres on SC, BCC and FCC lattices (lbm.c): creeping flow against Zick & Homsy (1982), then a Reynolds sweep."""
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); exe = "/tmp/lbm"; subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", H + "/lbm.c", "-o", exe, "-lm"], check=True)
f = H + "/lbm.json"; R = json.load(open(f)) if os.path.exists(f) else {}
env = dict(os.environ, OMP_NUM_THREADS="2")
def go(k, *a):
    if k not in R: R[k] = json.loads(subprocess.run([exe] + [str(x) for x in a], capture_output=True, text=True, env=env).stdout); json.dump(R, open(f, "w"), indent=1)
    print(k, R[k], flush=True)
import math
KF = {1: 397, 2: 1994, 4: 5798}; RAT = {1: 1.0, 2: math.sqrt(3) / 2, 4: math.sqrt(2) / 2}
for t in (1, 2, 4):
    for N in (32, 48, 64, 96): go(f"st_{t}_{N}", N, t, 1e-6, 0.1667, 20000)
for t in (1, 2, 4):                      # target Re by force: U = Re nu / dp, g = f U nu / dp^2, f guessed as viscous + inertial part
    for Re in (1, 5, 20, 60):
        N = 80; dp = N * RAT[t]; nu = min(.1667, .03 * dp / Re); U = Re * nu / dp; g = KF[t] * (1 + .01 * Re) * U * nu / dp ** 2; go(f"re_{t}_{Re}", N, t, g, nu, 40000)
