"""Run one cavitating valve case (interPhaseChangeFoam) in resumable segments (Chmltech Online Journal, Vol. 106, Issue 34).

Usage: python3 run_cav.py cases/<name> [seconds]
Runs in segments of 0.01 s of flow time, restarting from the latest written time (written every 0.005 s), so an
interrupted run loses at most one segment. After each segment every new written time is post-processed (flow, tap
pressures, vapour volume). The run ends at the case's end time; the result is the mean over its last 0.02 s, with the
spread of the written values over that window as the measure of unsteadiness.
"""
import json, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import post

SEG = 0.01
ENV = "source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; "


def sh(cmd, case, log):
    with open(os.path.join(case, log), "w") as f:
        return subprocess.run(["bash", "-c", ENV + cmd], cwd=case, stdout=f, stderr=subprocess.STDOUT).returncode


def times(case):
    return sorted((d for d in os.listdir(case) if re.fullmatch(r"[\d.eE+-]+", d) and os.path.isdir(os.path.join(case, d))
                   and float(d) > 0), key=float)


def main(case, budget=520):
    t0 = time.time()
    meta = json.load(open(os.path.join(case, "case.json")))
    hp = os.path.join(case, "history.json")
    hist = json.load(open(hp)) if os.path.exists(hp) else []
    T = meta["t_end"]
    while True:
        last = post.latest(case); tl = float(last) if last else 0.0
        if tl >= T - 1e-9 or time.time() - t0 > budget: break
        end = min(T, round(tl + SEG, 6))
        cd = os.path.join(case, "system", "controlDict")
        s = open(cd).read(); open(cd, "w").write(re.sub(r"endTime\s+[\d.eE+-]+;", f"endTime {end};", s))
        seg = len([f for f in os.listdir(case) if f.startswith("log.seg")]) + 1
        log = f"log.seg{seg:03d}"
        if sh("interPhaseChangeFoam", case, log): raise SystemExit(f"interPhaseChangeFoam failed, see {log}")
        done = {h["time"] for h in hist}
        for t in times(case):
            if float(t) in done: continue
            r = post.flow(case, t, meta); r.pop("profile"); hist.append(r)
        hist.sort(key=lambda h: h["time"]); json.dump(hist, open(hp, "w"), indent=1)
        cpu = re.findall(r"ExecutionTime = ([\d.]+)", open(os.path.join(case, log)).read())
        h = hist[-1]
        print(f"{os.path.basename(case)} t {h['time']:.3f}: q {h['q_out'] * 3600:.3f} m3/h, p1 {h['p1'] / 1e3:.1f} p2 {h['p2'] / 1e3:.1f} kPa, "
              f"vapour {h['vapour_volume_mm3']:.1f} mm3, cpu {cpu[-1] if cpu else '?'} s", flush=True)
    last = post.latest(case)
    fin = last is not None and float(last) >= T - 1e-9
    st = dict(finished=bool(fin), t=float(last) if last else 0)
    if fin:
        win = [h for h in hist if h["time"] > T - 0.02 + 1e-9]
        import statistics as S
        for k in ("q_out", "q_in", "p1", "p2", "vapour_volume_mm3"):
            v = [h[k] for h in win]; st[k] = S.mean(v); st[k + "_spread"] = max(v) - min(v)
        st["window"] = [h["time"] for h in win]
        cpu = 0.0
        for f in sorted(os.listdir(case)):
            if f.startswith("log.seg"):
                c = re.findall(r"ExecutionTime = ([\d.]+)", open(os.path.join(case, f)).read())
                if c: cpu += float(c[-1])
        st["cpu_s"] = cpu
        z = {}
        for f in sorted(os.listdir(case)):
            if f.startswith("log.seg"):
                for fld in re.findall(r"Solving for (\w+),[^\n]*No Iterations 0\b", open(os.path.join(case, f)).read()):
                    z[fld] = z.get(fld, 0) + 1
        st["zero_iteration_solves"] = z
    json.dump(st, open(os.path.join(case, "status.json"), "w"), indent=1)
    return st


if __name__ == "__main__":
    print(main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 520))
