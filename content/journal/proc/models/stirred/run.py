"""Run simpleFoam on a case in segments (restart from the latest time), recording the convergence monitors after each
segment (Np from the impeller torque and from the stationary walls, Nq) in monitor.json and deleting older time folders.
Stops when the monitors have changed by less than TOL over the last WINDOW iterations, or at MAX_IT.
Usage: python3 run.py cases/<name> [budget_seconds]"""
import json, os, re, shutil, subprocess, sys, time
import post

SEG, WINDOW, TOL, MAX_IT, MIN_IT = 250, 750, 0.005, 8000, 1500
OF = "source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; "


def times(case):
    return sorted((d for d in os.listdir(case) if re.fullmatch(r"\d+", d) and d != "0"), key=int)


def converged(mon):
    if not mon or mon[-1]["it"] < MIN_IT: return False
    ref = [r for r in mon if r["it"] <= mon[-1]["it"] - WINDOW]
    if not ref: return False
    a, b = ref[-1], mon[-1]
    return all(abs(b[k] - a[k]) <= TOL * abs(b[k]) for k in ("Np", "Np_stat", "Nq"))


def main(case, budget):
    t0 = time.time(); mf = os.path.join(case, "monitor.json")
    mon = json.load(open(mf)) if os.path.exists(mf) else []
    while time.time() - t0 < budget:
        ts = times(case); cur = int(ts[-1]) if ts else 0
        if converged(mon) or cur >= MAX_IT: print("done", cur); return True
        end = cur + SEG
        subprocess.run(["bash", "-c", OF + f"foamDictionary -entry endTime -set {end} system/controlDict >/dev/null; foamDictionary -entry writeInterval -set {SEG} system/controlDict >/dev/null"], cwd=case, check=True)
        n = len([f for f in os.listdir(case) if f.startswith("log.simpleFoam.")]) + 1
        with open(os.path.join(case, f"log.simpleFoam.{n}"), "w") as f:
            r = subprocess.run(["bash", "-c", OF + "simpleFoam"], cwd=case, stdout=f, stderr=subprocess.STDOUT)
        if r.returncode: raise SystemExit(f"simpleFoam failed, log.simpleFoam.{n}")
        a = post.analyse(case, str(end))
        pk = list(a["pumping"].values())[0]
        mon.append(dict(it=end, Np=a["Np"]["impeller"], Np_stat=a["Np"]["stationary"], Nq=pk["Nq"],
                        eps_ratio=a.get("dissipation", {}).get("ratio_to_shaft_power"),
                        res={k: v for k, v in a["solver"]["final_initial_residuals"].items()}))
        json.dump(mon, open(mf, "w"), indent=1)
        for d in times(case)[:-1]: shutil.rmtree(os.path.join(case, d))
        print(f"it {end}: Np {mon[-1]['Np']:.4f} Np_stat {mon[-1]['Np_stat']:.4f} Nq {mon[-1]['Nq']:.4f} "
              f"eps/P {mon[-1]['eps_ratio']:.3f}  {time.time() - t0:.0f}s", flush=True)
    return False


if __name__ == "__main__":
    case = os.path.abspath(sys.argv[1]); budget = float(sys.argv[2]) if len(sys.argv) > 2 else 480
    main(case, budget)
