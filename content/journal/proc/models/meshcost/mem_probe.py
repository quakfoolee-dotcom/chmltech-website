"""Measure peak memory (resident set) of the two steps a desktop run repeats: the OpenFOAM flow solve (20 iterations
restarted from a converged case, in a scratch copy) and the Python temperature eigen-solve of the jacket model.
Each probe runs in its own process so the peaks do not mix. Writes mem.json. Usage: python3 mem_probe.py"""
import json, os, re, resource, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "mem.json")


def probe_thermal(name):
    code = (f"import json,os,sys,resource; sys.path.insert(0, {os.path.join(HERE, '..', 'jacket')!r}); import post as P; "
            f"d={os.path.join(HERE, 'cases', name)!r}; m=json.load(open(os.path.join(d,'case.json'))); P.heat(d, P.latest(d), m); "
            f"print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)")
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    return int(r.stdout.strip().split()[-1]) / 1e6        # kB -> GB


def probe_solver(name):
    src = os.path.join(HERE, "cases", name)
    times = [x for x in os.listdir(src) if re.fullmatch(r"\d+", x) and x != "0"]
    t = max(times, key=int)
    tmp = tempfile.mkdtemp(prefix="mem_", dir=os.environ.get("TMPDIR", "/tmp"))
    for sub in ("system", "constant", t):
        shutil.copytree(os.path.join(src, sub), os.path.join(tmp, sub))
    cd = os.path.join(tmp, "system", "controlDict")
    s = open(cd).read(); s = re.sub(r"startFrom\s+\w+;", "startFrom latestTime;", s)
    s = re.sub(r"endTime\s+\d+;", f"endTime {int(t) + 20};", s); s = re.sub(r"writeInterval\s+\d+;", "writeInterval 100000;", s)
    open(cd, "w").write(s)
    code = (f"import subprocess,resource; subprocess.run(['bash','-c','source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; simpleFoam > log.mem 2>&1'], cwd={tmp!r}); "
            f"print(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)")
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    shutil.rmtree(tmp, ignore_errors=True)
    return int(r.stdout.strip().split()[-1]) / 1e6


if __name__ == "__main__":
    res = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for nm in ("hp_L1", "hp_L2", "hp_L3"):
        key = f"thermal_{nm}"
        if key not in res: res[key] = probe_thermal(nm); print(key, res[key], flush=True); json.dump(res, open(OUT, "w"), indent=1)
    for nm in ("lu160", "lu320", "hp_L2", "hp_L3"):
        key = f"solver_{nm}"
        if key not in res: res[key] = probe_solver(nm); print(key, res[key], flush=True); json.dump(res, open(OUT, "w"), indent=1)
    json.dump(res, open(OUT, "w"), indent=1)
