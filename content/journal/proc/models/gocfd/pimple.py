"""Transient SRFPimpleFoam continuation of a case whose steady solution does not settle (unsteady flow), then the
time average of the face flux phi and of nut over the last revolutions (saved as avg/phi_mean.npy, avg/nut_mean.npy).
Usage: python3 pimple.py cases/<name> [settle_revs=8] [avg_revs=8] [max_wall_s=540]   (resumable)"""
import glob, json, os, re, shutil, subprocess, sys, time
import numpy as np
import foamio, energy as E

OF = "source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; "


def setup(case):
    meta = json.load(open(os.path.join(case, "meta.json")))
    rev = 60.0 / meta["rpm"]; tc = os.path.join(case, "transient")
    if os.path.exists(os.path.join(tc, "setup.json")): return tc, json.load(open(os.path.join(tc, "setup.json")))
    os.makedirs(tc, exist_ok=True)
    for d in ("constant", "system"): shutil.copytree(os.path.join(case, d), os.path.join(tc, d), dirs_exist_ok=True)
    src = E.latest_time(case); shutil.copytree(os.path.join(case, src), os.path.join(tc, "0"), dirs_exist_ok=True)
    for f in ("phi",):
        p = os.path.join(tc, "0", f)
        if os.path.exists(p): os.remove(p)
    hdr = open(os.path.join(tc, "system", "controlDict")).read().split("application")[0]
    open(os.path.join(tc, "system", "controlDict"), "w").write(hdr + f"""
application SRFPimpleFoam; startFrom latestTime; startTime 0; stopAt endTime; endTime {rev:.6f}; deltaT {rev/400:.6e};
writeControl adjustableRunTime; writeInterval {rev/4:.6e}; purgeWrite 0; writeFormat ascii; writePrecision 8;
writeCompression off; timeFormat general; timePrecision 8; runTimeModifiable true; adjustTimeStep yes; maxCo 0.8;
""")
    fs = open(os.path.join(tc, "system", "fvSchemes")).read()
    fs = fs.replace("ddtSchemes { default steadyState; }", "ddtSchemes { default backward; }")
    open(os.path.join(tc, "system", "fvSchemes"), "w").write(fs)
    sol = open(os.path.join(tc, "system", "fvSolution")).read().split("SIMPLE")[0]
    sol = sol.replace('p { solver GAMG;', 'p { solver GAMG;').replace("relTol 0.05", "relTol 0.01")
    sol += """  pFinal { solver GAMG; smoother GaussSeidel; tolerance 1e-8; relTol 0; minIter 1; }
  "(Urel|k|omega)Final" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-9; relTol 0; minIter 1; }
}
PIMPLE { nOuterCorrectors 1; nCorrectors 2; nNonOrthogonalCorrectors 0; pRefCell 0; pRefValue 0; }
"""
    # close the solvers block properly: the split left it open
    sol = sol.replace("}\n  pFinal", "  pFinal", 1)
    open(os.path.join(tc, "system", "fvSolution"), "w").write(sol)
    st = dict(rev=rev, done_settle=False, done_avg=False)
    json.dump(st, open(os.path.join(tc, "setup.json"), "w")); return tc, st


def times(tc): return sorted(float(d) for d in os.listdir(tc) if re.fullmatch(r"[0-9.e+-]+", d) and d != "0")


def run(case, settle=8, avg=8, max_wall=540):
    t0 = time.time(); tc, st = setup(case); rev = st["rev"]; target = (settle + avg) * rev
    while time.time() - t0 < max_wall:
        ts = times(tc); cur = ts[-1] if ts else 0.0
        # end-time tolerance: within half a time step of the target counts as done (endTime is written to 6 decimals,
        # so a last time directory can sit just below the target and SRFPimpleFoam then has nothing left to run)
        if cur >= target - 0.5 * rev / 400: break
        end = min(cur + 2 * rev, target)
        cd = os.path.join(tc, "system", "controlDict"); s = open(cd).read()
        s = re.sub(r"endTime\s+[0-9.e+-]+;", f"endTime {end:.6f};", s); open(cd, "w").write(s)
        log = f"log.pimple.{len(glob.glob(os.path.join(tc, 'log.pimple.*'))):03d}"
        with open(os.path.join(tc, log), "w") as f:
            subprocess.run(["bash", "-c", OF + "SRFPimpleFoam"], cwd=tc, stdout=f, stderr=subprocess.STDOUT)
        txt = open(os.path.join(tc, log)).read()
        if "FOAM FATAL" in txt: raise SystemExit("fatal in " + log)
        ts = times(tc)
        if not ts or ts[-1] <= cur + 1e-9: break          # no progress: stop instead of looping on empty restarts
        for t in ts[:-1]:
            if t <= settle * rev + 1e-9:
                for d in os.listdir(tc):
                    if re.fullmatch(r"[0-9.e+-]+", d) and d != "0" and abs(float(d) - t) < 1e-9: shutil.rmtree(os.path.join(tc, d), ignore_errors=True)
    ts = times(tc)
    if ts and ts[-1] >= target - 0.5 * rev / 400 and not os.path.exists(os.path.join(case, "avg", "phi_mean.npy")):
        m = foamio.Mesh(tc)
        sel = [t for t in ts if t > settle * rev + 1e-9]
        name = lambda t: [d for d in os.listdir(tc) if re.fullmatch(r"[0-9.e+-]+", d) and abs(float(d) - t) < 1e-9][0]
        phis = np.array([E.read_surface_internal(tc, name(t), "phi", m.nint) for t in sel])
        nuts = np.array([foamio.read_field(tc, name(t), "nut", m)[0] for t in sel]) if os.path.exists(os.path.join(tc, name(sel[0]), "nut")) else np.zeros((len(sel), m.ncells))
        os.makedirs(os.path.join(case, "avg"), exist_ok=True)
        np.save(os.path.join(case, "avg", "phi_mean.npy"), phis.mean(0)); np.save(os.path.join(case, "avg", "nut_mean.npy"), nuts.mean(0))
        U = np.array([foamio.read_field(tc, name(t), "Urel", m)[0] for t in sel])
        tip = 2 * np.pi / rev * json.load(open(os.path.join(case, "meta.json")))["vessel"]["arm_r1"]
        fl = np.sqrt((((U - U.mean(0)) ** 2).sum(2) * m.V).sum(1) / m.V.sum()).mean() / tip
        json.dump(dict(snapshots=len(sel), revs_avg=avg, revs_settle=settle, rms_fluct_over_tip=float(fl)),
                  open(os.path.join(case, "avg", "avg.json"), "w"), indent=1)
        # free disk: keep only the last time directory
        for t in ts[:-1]: shutil.rmtree(os.path.join(tc, name(t)), ignore_errors=True)
    return dict(target=target, reached=ts[-1] if ts else 0, averaged=os.path.exists(os.path.join(case, "avg", "phi_mean.npy")))


if __name__ == "__main__":
    a = sys.argv
    print(run(a[1], int(a[2]) if len(a) > 2 else 8, int(a[3]) if len(a) > 3 else 8, float(a[4]) if len(a) > 4 else 540))
