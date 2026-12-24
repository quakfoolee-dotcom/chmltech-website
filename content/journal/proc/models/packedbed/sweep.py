"""Run every packed bed case, two at a time; finished cases are skipped (resumable)."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
C = {"base_c": "lev=0.7071", "base": "", "base_f": "lev=1.4142 it=6000",
     "dn15": "dn=0.15", "dn20": "dn=0.2", "dn30": "dn=0.3", 
     "dp1": "dp=0.001", "dp15": "dp=0.0015", "dp6": "dp=0.006", "dp12": "dp=0.012",
     "dn20_dp15": "dn=0.2 dp=0.0015", "dn20_dp6": "dn=0.2 dp=0.006", "dn30_dp6": "dn=0.3 dp=0.006",
     "L05": "L=0.5", "L1": "L=1", "dn20_L05": "dn=0.2 L=0.5",
     "hs15": "hs=0.15", "hs60": "hs=0.6", "dn20_hs15": "dn=0.2 hs=0.15", "dn20_hs60": "dn=0.2 hs=0.6",
     "U10": "U0=0.1", "U60": "U0=0.6", "darcy": "dn=0.2 dp=0.0003 U0=0.05",
     "dn136": "dn=0.1365", "dn15_dp12": "dn=0.15 dp=0.012", "dn20_dp12": "dn=0.2 dp=0.012", "dn30_dp12": "dn=0.3 dp=0.012",
     "prof7": "prof=1",
     "baf15": "baffle=0.15", "baf20": "baffle=0.2", "baf30": "baffle=0.3"}
def go(n):
    if os.path.exists(os.path.join(HERE, "cases", n, "post.json")): return
    a = C[n].split(); a += [] if any(s.startswith("it=") for s in a) else ["it=2500"]
    r = subprocess.run([sys.executable, "run.py", n] + a, cwd=HERE, capture_output=True, text=True); print(n, r.stdout[-90:].strip(), r.stderr[-200:], flush=True)
if __name__ == "__main__":
    with ThreadPoolExecutor(2) as ex: list(ex.map(go, sys.argv[1:] or C))
