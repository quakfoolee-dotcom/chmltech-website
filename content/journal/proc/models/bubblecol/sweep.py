"""Run every bubble column case, n at a time; finished cases are skipped (resumable). Usage: sweep.py [n]"""
import os, subprocess, sys, shutil
from concurrent.futures import ThreadPoolExecutor
import post
H = os.path.dirname(os.path.abspath(__file__)); B = ["tend=40", "tavg=20", "dt=0.01"]
C = {}
for n, us in ((4, (.16, .03, .35, .09, .25, .06)), (0, (.03, .16, .35, .09)), (2, (.16, .35))):
    for U in us: C[f"n{n}_U{round(U*100):02d}"] = f"n={n} U={U}"
C.update({"n4_U16_f": "n=4 U=0.16 lev=1.0", "n4_U16_d5": "n=4 U=0.16 d=0.005", "n4_U16_d8": "n=4 U=0.16 d=0.008", "n0_U03_d5": "n=0 U=0.03 d=0.005", "n0_U03_d8": "n=0 U=0.03 d=0.008"})
C.update({f"n4_U{round(U*100):02d}_f": f"n=4 U={U} lev=1.0" for U in (.09, .03, .25, .06)}); C["n4_U16_td"] = "n=4 U=0.16 td=1 dt=0.003"
def go(k):
    if os.path.exists(f"{H}/cases/{k}/post.json"): return
    a = B + C[k].split() + (["dt=0.003"] if "U=0.35" in C[k] else []); a += [] if "lev=" in C[k] else ["lev=0.75"]; done = os.path.isdir(f"{H}/cases/{k}/40"); p = subprocess.run([sys.executable, "case.py", k] + a if not done else ["true"], cwd=H, capture_output=True, text=True)
    try:
        if not open(f"{H}/cases/{k}/log.solve").read().rstrip().endswith("End"): raise RuntimeError("solver did not finish")
        r = post.post(k); print(k, p.stdout.strip(), "holdup %.4f +- %.4f liquid %.3f/%.3f umax %.2f cpu %.0f" % (r["holdup"], r["holdup_se"], r["liquid"], r["liquid_end"], r["u_max"], r["cpu"]), flush=True)
        for t in os.listdir(f"{H}/cases/{k}"):
            if t.replace(".", "").isdigit() and 0 < float(t) < 40: shutil.rmtree(f"{H}/cases/{k}/{t}")
    except Exception as e: print(k, "FAILED", p.stdout.strip(), repr(e), flush=True)
if __name__ == "__main__":
    with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 2) as ex: list(ex.map(go, sys.argv[2:] or C))
