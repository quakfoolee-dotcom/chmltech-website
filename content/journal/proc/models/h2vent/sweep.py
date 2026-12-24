"""Run every enclosure case (steady, local time stepping), n at a time; finished cases are skipped (resumable). Usage: sweep.py [n]"""
import os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import case, post
END, T0 = 5500, 4500
H = os.path.dirname(os.path.abspath(__file__)); B = "co=0.6 "
C = {}
def add(g, h, qs, x="", tag=""):
    for q in qs: C[f"{g}_h{round(h*100)}{tag}_q{q}"] = f"gas={g} h={h} Q={q} {x}"
add("He", .27, (210, 70)); add("He", 1.38, (210, 70)); add("H2", 1.38, (70, 10)); add("He", 1.07, (210,)); add("He", 1.97, (210,)); add("H2", .27, (210, 70, 10)); add("H2", 1.38, (210, 35)); add("H2", 1.97, (70, 10))
add("He", 1.58, (210,), "ht=0.045", "_t45"); add("He", .27, (35,))
C.update({"He_h27_q210_c": "h=0.27 Q=210 lev=0.5", "He_h138_q210_c": "h=1.38 Q=210 lev=0.5", "He_h27_q210_ke": "h=0.27 Q=210 model=kEpsilon", "He_h138_q210_ke": "h=1.38 Q=210 model=kEpsilon",
          "He_h27_q210_lam": "h=0.27 Q=210 model=laminar", "He_h27_q210_f": "h=0.27 Q=210 lev=1.0", "He_h138_q210_f": "h=1.38 Q=210 lev=1.0", "He_h27_q70_f": "h=0.27 Q=70 lev=1.0 dtmax=0.05", "He_h27_q70_lam": "h=0.27 Q=70 model=laminar"})
def go(n):
    """Stage 1: 2,500 iterations from rest. Stage 2: continue to END with a larger cap on the local time step, because the upper layer
    settles slowly; if that run fails it is repeated with the first cap. Averages are taken over the saved times from T0 on."""
    d = f"{H}/cases/{n}"
    if os.path.exists(f"{d}/constant/polyMesh/points") and os.path.exists(f"{d}/{END}/U"): return
    q = float(C[n].split("Q=")[1].split()[0]); a = (B + C[n]).split(); a += [] if "lev=" in C[n] else ["lev=0.7"]; cap = 0.05 if q > 100 else 0.1 if q > 30 else 0.2; a += ["it=2500"] + ([] if "dtmax" in C[n] else [f"dtmax={cap}"])
    if not os.path.exists(f"{d}/2500/U"): print(n, "solving", flush=True); subprocess.run([sys.executable, "case.py", n] + a, cwd=H, capture_output=True)
    first = open(f"{d}/log.solve").read()
    for dt in ((0.3 if q > 100 else 0.2), cap / 2 if "dtmax" in C[n] else cap):
        for t in os.listdir(d):
            if re.fullmatch(r"\d+", t) and int(t) > 2500: shutil.rmtree(f"{d}/{t}")
        for f, p, r in (("fvSolution", r"maxDeltaT [\d.]+", f"maxDeltaT {dt}"), ("controlDict", r"endTime \d+", f"endTime {END}")):
            s = re.sub(p, r, open(f"{d}/system/{f}").read()); open(f"{d}/system/{f}", "w").write(s)
        e = case.sh(d, "rhoReactingBuoyantFoam", "log.solve2")
        if e == 0 and os.path.exists(f"{d}/{END}/U"): break
        print(n, "stage 2 failed at", dt, flush=True)
    s2 = open(f"{d}/log.solve2").read(); cpu = sum(float(re.findall(r"ExecutionTime = ([\d.]+)", s)[-1]) for s in (first, s2)); open(f"{d}/log.solve", "w").write(first + s2 + f"\nExecutionTime = {cpu:.2f} s  (both stages)\n")
    try: r = post.post(n, T0); print(n, "peak at each saved time", [(int(t), round(p, 2), round(b, 2)) for t, p, b in r["hist"]], "cpu %.0f" % cpu, flush=True)
    except Exception as e: print(n, "FAILED", e, flush=True)
if __name__ == "__main__":
    a = sys.argv[2:] or list(C)
    with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 2) as ex: list(ex.map(go, a))
