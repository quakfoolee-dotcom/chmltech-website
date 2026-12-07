"""Build the downloads of the valve cavitation paper (Chmltech Online Journal, Vol. 106, Issue 34):
assets/journal/code/chmltech-valve-cavitation-cfd-model.zip and valve_appendix.py.

The zip holds the scripts, every case set-up (dictionaries and initial fields; no mesh or solution, which blockMesh and the
scripts regenerate; the large mapped initial fields of the cavitating runs are left out and rebuilt by case.py),
per-case results (case.json, status.json, monitor.json or history.json, post.json), gzipped meshing logs and solver logs (trimmed: every 20th
iteration, every 200th cavitating time step, and every skipped solve, bounding message, warning and error),
results.json, RESULTS.md and README.md. Unzipped anywhere, `python3 -I summarise.py --from-zip` rebuilds results.json from
the shipped per-case results; README.md gives the order in which to rerun the cases from scratch."""
import glob, gzip, json, os, re, shutil, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CODE = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "assets", "journal", "code"))
SCRIPTS = ["valve.py", "meshes.py", "case.py", "foamio.py", "post.py", "run.py", "run_cav.py", "runqueue.py", "cavqueue.py",
           "summarise.py", "export.py", "reach.py", "results_md.py", "valve_appendix.py", "make_zip.py", "results.json", "RESULTS.md", "README.md"]
ZIP = "chmltech-valve-cavitation-cfd-model.zip"


def write_post_json():
    """Freeze the post-processed result of each case's final time (so summarise.py runs without the fields)."""
    import post
    for case in sorted(glob.glob(os.path.join(HERE, "cases", "*"))):
        if not os.path.exists(os.path.join(case, "status.json")): continue
        meta = json.load(open(os.path.join(case, "case.json")))
        if "valve_in" not in meta: continue          # periodic pipe precursors have no restriction to post-process
        t = post.latest(case)
        if t is None: continue
        r = post.flow(case, t, meta)
        json.dump(r, open(os.path.join(case, "post.json"), "w"))


ALWAYS = re.compile(rb".*(No Iterations 0|[Ee]rror|FOAM (FATAL|Warning)|bounding)")


def trim_log(data, every, head=60, tail=300):
    """Solver logs are large (the cavitating runs' 30-60 MB each). The zip keeps each log's first and last lines whole, every
    line of every <every>-th time step in between, and every skipped solve ("No Iterations 0"), bounding message, warning
    or error anywhere; the full logs come from a rerun."""
    L = data.split(b"\n")
    if len(L) <= head + tail: return data
    out, n, keep = [], 0, False
    for x in L[head:-tail]:
        if x.startswith(b"Time = "):
            n += 1; keep = (n % every == 0)
        if keep or ALWAYS.match(x): out.append(x)
    return b"\n".join(L[:head] + [b"// ... trimmed for the download: every %d-th time step kept whole, plus every skipped solve, bounding message, warning and error ..." % every] + out + L[-tail:])


def main():
    write_post_json()
    os.makedirs(CODE, exist_ok=True)
    out = os.path.join(CODE, ZIP)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for s in SCRIPTS: z.write(os.path.join(HERE, s), f"valve/{s}")
        for case in sorted(glob.glob(os.path.join(HERE, "cases", "*"))):
            name = os.path.basename(case)
            if not os.path.exists(os.path.join(case, "status.json")): continue
            for f in sorted(glob.glob(os.path.join(case, "system", "*"))): z.write(f, f"valve/cases/{name}/system/{os.path.basename(f)}")
            if not name.startswith("cav"):
                for f in sorted(glob.glob(os.path.join(case, "0.orig", "*"))): z.write(f, f"valve/cases/{name}/0.orig/{os.path.basename(f)}")
            for f in sorted(glob.glob(os.path.join(case, "constant", "*"))):
                if os.path.isfile(f): z.write(f, f"valve/cases/{name}/constant/{os.path.basename(f)}")
            for f in ("case.json", "monitor.json", "history.json", "status.json", "post.json", "reach.json", "inlet_profile.json"):
                if os.path.exists(os.path.join(case, f)): z.write(os.path.join(case, f), f"valve/cases/{name}/{f}")
            for f in sorted(glob.glob(os.path.join(case, "log.*"))):
                data = open(f, "rb").read()
                data = re.sub(rb"/[^\s]*/valve/cases/", b"valve/cases/", data)      # no absolute build paths in the shipped logs
                data = re.sub(rb"/home/[^\s]*", b"<path>", data)
                if os.path.basename(f).startswith(("log.seg", "log.simpleFoam")):
                    data = trim_log(data, 200 if name.startswith("cav") else 20)
                z.writestr(f"valve/cases/{name}/{os.path.basename(f)}.gz", gzip.compress(data))
    shutil.copy(os.path.join(HERE, "valve_appendix.py"), os.path.join(CODE, "valve_appendix.py"))
    print(out, f"{os.path.getsize(out) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
