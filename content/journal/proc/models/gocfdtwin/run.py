"""Run SRFSimpleFoam in resumable chunks until the residual controls are met (or a cap).
Usage: python3 run.py cases/<name> [max_wall_s=540] [cap_iters=20000]"""
import glob, json, os, re, subprocess, sys, time

OF = "source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; "


def latest(case):
    ts = [float(os.path.basename(d)) for d in glob.glob(os.path.join(case, "[0-9]*")) if re.fullmatch(r"[0-9.]+", os.path.basename(d))]
    return max(ts) if ts else 0.0


def run(case, max_wall=540, cap=20000, chunk=500):
    t0 = time.time(); stat = os.path.join(case, "run_status.json")
    st = json.load(open(stat)) if os.path.exists(stat) else dict(done=False, iters=0, logs=[])
    while not st["done"] and time.time() - t0 < max_wall and latest(case) < cap:
        start = latest(case); end = int(start + chunk)
        cd = os.path.join(case, "system", "controlDict"); s = open(cd).read()
        s = re.sub(r"endTime\s+[0-9.]+;", f"endTime {end};", s); open(cd, "w").write(s)
        log = f"log.SRF.{int(start):06d}"
        with open(os.path.join(case, log), "w") as f:
            subprocess.run(["bash", "-c", OF + "SRFSimpleFoam"], cwd=case, stdout=f, stderr=subprocess.STDOUT)
        txt = open(os.path.join(case, log)).read()
        st["logs"].append(log)
        if "FOAM FATAL" in txt or "Floating point exception (core" in txt or "sigFpe" in txt:
            st["error"] = log; break
        if "SIMPLE solution converged" in txt: st["done"] = True
        st["iters"] = latest(case)
        skipped = len(re.findall(r"No Iterations 0", txt))
        st.setdefault("skipped_solves", 0); st["skipped_solves"] += skipped
        json.dump(st, open(stat, "w"), indent=1)
    st["iters"] = latest(case); json.dump(st, open(stat, "w"), indent=1)
    return st


if __name__ == "__main__":
    a = sys.argv
    print(run(a[1], float(a[2]) if len(a) > 2 else 540, int(a[3]) if len(a) > 3 else 20000))
