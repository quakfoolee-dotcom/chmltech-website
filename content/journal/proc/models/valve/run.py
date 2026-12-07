"""Run one single-phase valve case in segments until it settles (Chmltech Online Journal, Vol. 106, Issue 34).

Usage: python3 run.py cases/<name> [seconds]
Meshes the case if needed, then runs simpleFoam in segments of 500 iterations, restarting from the latest time, so an
interrupted run loses at most one segment. After each segment it computes the pressure drop between the IEC taps and the
minimum pressure; it stops when, over the last 1,000 iterations, both changed by less than 0.05% of the pressure drop
and the outlet flow matches the inlet flow within 0.1%. A case that has not settled after 4,000 iterations is stopped
and flagged (converged: false); its results are then the mean of the last four monitor points (2,000 iterations), with
their range. monitor.json holds the history; status.json the outcome.
"""
import json, os, re, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import post

SEG, TOL = 500, 5e-4
MAXIT = int(os.environ.get("MAXIT", 4000))   # iteration cap; the Issue 34 revision ran the full-lift medium and fine trims on to 8,000
ENV = "source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; "


def sh(cmd, case, log):
    with open(os.path.join(case, log), "w") as f:
        return subprocess.run(["bash", "-c", ENV + cmd], cwd=case, stdout=f, stderr=subprocess.STDOUT).returncode


def mesh(case):
    if not os.path.exists(os.path.join(case, "constant", "polyMesh", "owner")):
        if sh("blockMesh", case, "log.blockMesh"): raise SystemExit("blockMesh failed")
        sh("checkMesh", case, "log.checkMesh")
    if not os.path.isdir(os.path.join(case, "0")): shutil.copytree(os.path.join(case, "0.orig"), os.path.join(case, "0"))


def converged(mon):
    if len(mon) < 3: return False
    a, b = mon[-3], mon[-1]
    dp = abs(b["dp"])
    return (abs(b["dp"] - a["dp"]) < TOL * dp and abs(b["p_min"] - a["p_min"]) < TOL * dp
            and abs(b["p_min_turb"] - a["p_min_turb"]) < TOL * dp and abs(b["q_out"] / b["q_in"] - 1) < 1e-3)


def zero_iter(case):
    out = {}
    for f in sorted(os.listdir(case)):
        if f.startswith("log.seg"):
            for fld in re.findall(r"Solving for (\w+),[^\n]*No Iterations 0\b", open(os.path.join(case, f)).read()):
                out[fld] = out.get(fld, 0) + 1
    return out


def main(case, budget=520):
    t0 = time.time(); mesh(case)
    mp = os.path.join(case, "monitor.json")
    mon = json.load(open(mp)) if os.path.exists(mp) else []
    while not converged(mon) and (not mon or mon[-1]["time"] < MAXIT):
        if time.time() - t0 > budget: break
        last = post.latest(case); start = float(last) if last else 0.0
        end = int(start) + SEG
        cd = os.path.join(case, "system", "controlDict")
        s = open(cd).read(); open(cd, "w").write(re.sub(r"endTime\s+\d+;", f"endTime {end};", s))
        seg = len([f for f in os.listdir(case) if f.startswith("log.seg")]) + 1
        log = f"log.seg{seg:03d}"
        if sh("simpleFoam", case, log): raise SystemExit(f"simpleFoam failed, see {log}")
        txt = open(os.path.join(case, log)).read()
        r = post.main(case); r.pop("profile")
        cpu = re.findall(r"ExecutionTime = ([\d.]+)", txt)
        r["cpu_s"] = (mon[-1]["cpu_s"] if mon else 0) + (float(cpu[-1]) if cpu else 0)
        res = {}
        for name, v in re.findall(r"Solving for (\w+), Initial residual = ([\d.eE+-]+)", txt): res[name] = float(v)
        r["residuals"] = res
        mon.append(r); json.dump(mon, open(mp, "w"), indent=1)
        print(f"{os.path.basename(case)} it {r['time']:.0f}: dp {r['dp']:.1f} Pa, p1-pmin {r['p1'] - r['p_min']:.1f}, "
              f"q {r['q_out'] / r['q_in']:.5f}, cpu {r['cpu_s']:.0f}s", flush=True)
    st = dict(converged=bool(converged(mon)), iterations=mon[-1]["time"] if mon else 0, zero_iteration_solves=zero_iter(case),
              cpu_s=mon[-1]["cpu_s"] if mon else 0)
    if not st["converged"] and len(mon) >= 4:
        win = mon[-4:]
        st["window"] = [w["time"] for w in win]
        for k in ("dp", "p1", "p2", "p_min", "p_min_turb", "q_out", "q_in"):
            v = [w[k] for w in win]; st[k + "_mean"] = sum(v) / len(v); st[k + "_range"] = max(v) - min(v)
    json.dump(st, open(os.path.join(case, "status.json"), "w"), indent=1)
    return st


if __name__ == "__main__":
    print(main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 520))
