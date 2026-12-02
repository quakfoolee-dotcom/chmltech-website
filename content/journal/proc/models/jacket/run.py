"""Run one jacket case in segments until its results settle (Chmltech Online Journal, Vol. 106, Issue 26).

Usage: python3 run.py cases/<name> [seconds]
Meshes the case if needed, then runs simpleFoam in segments of 250 iterations (restart from the latest time, so an
interrupted run loses at most one segment). After each segment it computes the friction factor, the wall shear /
pressure-gradient balance and the Nusselt number, and stops when, over the last 1,000 iterations, Nu and f each changed
by less than 0.1% and the force balance (wall shear against the driving pressure gradient) is within 2%. Logs are kept per segment; monitor.json holds the history.
"""
import json, os, re, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import post

SEG, MAXIT, TOL, BAL = 250, 30000, 1e-3, 2e-2
ENV = "source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; "


def sh(cmd, case, log):
    with open(os.path.join(case, log), "w") as f:
        return subprocess.run(["bash", "-c", ENV + cmd], cwd=case, stdout=f, stderr=subprocess.STDOUT).returncode


def mesh(case):
    if os.path.exists(os.path.join(case, "constant", "polyMesh", "owner")):
        if not os.path.isdir(os.path.join(case, "0")): shutil.copytree(os.path.join(case, "0.orig"), os.path.join(case, "0"))
        return
    if sh("blockMesh", case, "log.blockMesh"): raise SystemExit("blockMesh failed")
    if os.path.exists(os.path.join(case, "system", "createPatchDict")):
        if sh("createPatch -overwrite", case, "log.createPatch"): raise SystemExit("createPatch failed")
    if os.path.exists(os.path.join(case, "system", "snappyHexMeshDict")):
        if sh("snappyHexMesh -overwrite", case, "log.snappyHexMesh"): raise SystemExit("snappyHexMesh failed")
    sh("checkMesh", case, "log.checkMesh")
    if not os.path.isdir(os.path.join(case, "0")): shutil.copytree(os.path.join(case, "0.orig"), os.path.join(case, "0"))


def converged(mon, family=""):
    """Straight channels: Nu and the wall-shear friction factor steady and the shear balancing the driving gradient.
    Dimple cell: the posts add form drag, so Nu and the driving pressure gradient must be steady instead."""
    if len(mon) < 5: return False
    a, b = mon[-5], mon[-1]
    if family == "dimple":
        return abs(b["Nu_dh"] / a["Nu_dh"] - 1) < TOL and abs(b["dp_per_m_Pa"] / a["dp_per_m_Pa"] - 1) < TOL
    return (abs(b["Nu_dh"] / a["Nu_dh"] - 1) < TOL and abs(b["f"] / a["f"] - 1) < TOL and abs(b["force_balance"]) < BAL)


def zero_iter_count(case):
    n = 0
    for f in os.listdir(case):
        if f.startswith("log.seg"):
            n += len(re.findall(r"No Iterations 0\b", open(os.path.join(case, f)).read()))
    return n


def main(case, budget=500):
    t0 = time.time()
    mesh(case)
    mp = os.path.join(case, "monitor.json")
    mon = json.load(open(mp)) if os.path.exists(mp) else []
    meta = json.load(open(os.path.join(case, "case.json")))
    while not converged(mon, meta['family']) and (not mon or mon[-1]["time"] < MAXIT):
        if time.time() - t0 > budget: break
        last = post.latest(case)
        start = float(last) if last else 0.0
        end = int(start) + SEG
        cd = os.path.join(case, "system", "controlDict")
        s = open(cd).read(); s = re.sub(r"endTime\s+\d+;", f"endTime         {end};", s); open(cd, "w").write(s)
        seg = len([f for f in os.listdir(case) if f.startswith("log.seg")]) + 1
        if sh("simpleFoam", case, f"log.seg{seg:03d}"): raise SystemExit(f"simpleFoam failed, see log.seg{seg:03d}")
        r = post.main(case)
        cpu = re.findall(r"ExecutionTime = ([\d.]+)", open(os.path.join(case, f"log.seg{seg:03d}")).read())
        r_mon = {k: r[k] for k in ("time", "Nu_dh", "h", "f", "dp_per_m_Pa", "force_balance")}
        r_mon["cpu_s"] = (mon[-1]["cpu_s"] if mon else 0) + (float(cpu[-1]) if cpu else 0)
        res = re.findall(r"Solving for (\w+), Initial residual = ([\d.eE+-]+)", open(os.path.join(case, f"log.seg{seg:03d}")).read())
        last_res = {}
        for name, v in res: last_res[name] = float(v)
        r_mon["residuals"] = last_res
        mon.append(r_mon); json.dump(mon, open(mp, "w"), indent=1)
        print(f"{os.path.basename(case)} it {r['time']:.0f}: Nu {r['Nu_dh']:.2f} f {r['f']:.5f} balance {r['force_balance']:+.4f} cpu {r_mon['cpu_s']:.0f}s", flush=True)
    done = converged(mon, meta['family'])
    status = dict(converged=bool(done), iterations=mon[-1]["time"] if mon else 0, zero_iteration_solves=zero_iter_count(case))
    json.dump(status, open(os.path.join(case, "status.json"), "w"), indent=1)
    print(json.dumps(status))
    return done


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 500)
