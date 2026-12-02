"""Build the downloads of the jacket paper (Chmltech Online Journal, Vol. 106, Issue 26):
assets/journal/code/chmltech-reactor-jacket-cfd-model.zip, chmltech-reactor-jacket-solved-fields.zip and
jacket_appendix.py. The model zip holds the scripts, every case set-up (dictionaries and initial fields; no mesh or
solution, which the scripts regenerate), convergence monitors, status files, gzipped solver and meshing logs,
validation.json, results.json, RESULTS.md and README.md. Unzipped anywhere, `python3 summarise.py` rebuilds results.json
from the shipped per-case results (post.json, monitor.json, status.json, case.json, checkMesh logs); README.md gives the
order in which to rerun the cases from scratch."""
import glob, gzip, json, os, re, shutil, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "assets", "journal", "code"))
FIELDS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "assets", "data", "cfd", "jacket"))
SCRIPTS = ["jacket.py", "meshes.py", "case.py", "foamio.py", "thermal.py", "post.py", "run.py", "runqueue.py", "validate.py",
           "summarise.py", "export.py", "results_md.py", "jacket_appendix.py", "make_zip.py", "post_values.json",
           "validation.json", "results.json", "RESULTS.md", "README.md"]


def fill_appendix():
    """Write the CFD-to-Gnielinski ratios (results.json, finest mesh) into jacket_appendix.py."""
    d = json.load(open(os.path.join(HERE, "results.json")))["duty"]
    ratio = {k: d[k]["h_cfd"] / d[k]["h_gnielinski"] for k in ("plain", "dimple", "halfpipe")}
    p = os.path.join(HERE, "jacket_appendix.py"); s = open(p, encoding="utf-8").read()
    s = re.sub(r'CFD_OVER_GNIELINSKI = \{[^}]*\}',
               'CFD_OVER_GNIELINSKI = {' + ", ".join(f'"{k}": {ratio[k]:.3f}' for k in ("plain", "dimple", "halfpipe")) + '}', s)
    open(p, "w", encoding="utf-8").write(s)


def fields_zip():
    out = os.path.join(CODE, "chmltech-reactor-jacket-solved-fields.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for n in ("plain", "dimple", "halfpipe"): z.write(os.path.join(FIELDS, n + ".json"), f"jacket-fields/{n}.json")
        z.writestr("jacket-fields/README.txt",
                   "Solved fields of the three jacket sections of reactor R-101 (Chmltech Online Journal Vol. 106, Issue 26):\n"
                   "steady RANS, k-omega SST to the wall, periodic fully developed flow and temperature, finest mesh.\n"
                   "plain.json, halfpipe.json: the cross-section on a regular grid, arrays [y][x]: speed (m/s) and theta (temperature\n"
                   "excess over the wall divided by its bulk value; 0 at the heated vessel wall); wall_x, wall_h: local heat transfer\n"
                   "coefficient (W/m2.K) along the heated wall. dimple.json: the plane midway across the gap, arrays [z][x] (z along\n"
                   "the flow): speed, ux, uz (m/s) and wall_h, the local coefficient on the vessel wall; posts are (x, z) centres, m.\n"
                   "null marks points outside the fluid. Quak Foo Lee, Chmltech Ltd., Vancouver, BC.\n")
    print(out, f"{os.path.getsize(out) / 1e6:.2f} MB")


def main():
    fill_appendix()
    fields_zip()
    os.makedirs(CODE, exist_ok=True)
    out = os.path.join(CODE, "chmltech-reactor-jacket-cfd-model.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for s in SCRIPTS: z.write(os.path.join(HERE, s), f"jacket/{s}")
        for case in sorted(glob.glob(os.path.join(HERE, "cases", "*"))):
            name = os.path.basename(case)
            for sub in ("system", "0.orig"):
                for f in sorted(glob.glob(os.path.join(case, sub, "*"))): z.write(f, f"jacket/cases/{name}/{sub}/{os.path.basename(f)}")
            for f in ("transportProperties", "turbulenceProperties"):
                z.write(os.path.join(case, "constant", f), f"jacket/cases/{name}/constant/{f}")
            for f in ("case.json", "monitor.json", "status.json", "post.json"):
                if os.path.exists(os.path.join(case, f)): z.write(os.path.join(case, f), f"jacket/cases/{name}/{f}")
            for f in sorted(glob.glob(os.path.join(case, "log.*"))):
                z.writestr(f"jacket/cases/{name}/{os.path.basename(f)}.gz", gzip.compress(open(f, "rb").read()))
    shutil.copy(os.path.join(HERE, "jacket_appendix.py"), os.path.join(CODE, "jacket_appendix.py"))
    print(out, round(os.path.getsize(out) / 1e6, 2), "MB")


if __name__ == "__main__":
    main()
