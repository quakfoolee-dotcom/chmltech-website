"""Build the downloadable model: assets/journal/code/chmltech-stirred-reactor-cfd-model.zip and stirred_appendix.py.
The zip holds the scripts, every case set-up (dictionaries, impeller STL, initial fields; no mesh or solution, which the
scripts regenerate), convergence monitors, gzipped solver and meshing logs, results.json, RESULTS.md and README.md."""
import glob, gzip, io, os, shutil, zipfile
import reactor as R

HERE = R.HERE
CODE = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "assets", "journal", "code"))
SCRIPTS = ["reactor.py", "geometry.py", "case.py", "mesh.py", "foamio.py", "post.py", "run.py", "runqueue.py", "export.py",
           "summarise.py", "stirred_appendix.py", "make_zip.py", "post_values.json", "results.json", "RESULTS.md", "README.md"]


def fill_appendix():
    """Write the solved Np and Nq (results.json, medium mesh, impeller torque) into stirred_appendix.py."""
    import json, re
    c = json.load(open(os.path.join(HERE, "results.json")))["comparison"]
    p = os.path.join(HERE, "stirred_appendix.py"); s = open(p, encoding="utf-8").read()
    for name, key in (("Rushton turbine", "rushton"), ("Pitched blade turbine", "pbt"), ("Hydrofoil (generic, 4 blades)", "hydrofoil")):
        s = re.sub(r'("%s": )\([^)]*\)' % re.escape(name), r'\g<1>(%.5f, %.5f)' % (c[key]["Np_torque"], c[key]["Nq_cfd"]), s)
    open(p, "w", encoding="utf-8").write(s)


def fields_zip():
    """Solved flow fields of the three impellers (assets/data/cfd/stirred/*.json) as a download."""
    src = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "assets", "data", "cfd", "stirred"))
    out = os.path.join(CODE, "chmltech-stirred-reactor-solved-fields.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for n in ("rushton", "pbt", "hydrofoil"): z.write(os.path.join(src, n + ".json"), f"stirred-fields/{n}.json")
        z.writestr("stirred-fields/README.txt", "Solved mean flow of reactor R-101 at 84 rpm (Chmltech Online Journal Vol. 106, Issue 24): steady MRF, standard k-epsilon.\n"
                   "Each file: two vertical planes (through a baffle, midway between baffles) on an (r, z) grid, arrays indexed [r][z],\n"
                   "and a coarse 3D field of the whole tank indexed [r][theta][z]. Velocities in m/s, cylindrical components\n"
                   "(ur outward, ut in the direction of rotation, uz up); k in m2/s2. Quak Foo Lee, Chmltech Ltd., Vancouver, BC.\n")
    print(out, f"{os.path.getsize(out) / 1e6:.1f} MB")


def main():
    fill_appendix()
    fields_zip()
    R.freeze()
    os.makedirs(CODE, exist_ok=True)
    out = os.path.join(CODE, "chmltech-stirred-reactor-cfd-model.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for s in SCRIPTS: z.write(os.path.join(HERE, s), f"stirred/{s}")
        for case in sorted(glob.glob(os.path.join(HERE, "cases", "*"))):
            name = os.path.basename(case)
            for sub in ("system", "0.orig"):
                for f in glob.glob(os.path.join(case, sub, "*")): z.write(f, f"stirred/cases/{name}/{sub}/{os.path.basename(f)}")
            for f in ("transportProperties", "turbulenceProperties", "MRFProperties", "triSurface/impeller.stl"):
                p = os.path.join(case, "constant", f)
                if os.path.exists(p): z.write(p, f"stirred/cases/{name}/constant/{f}")
            if os.path.exists(os.path.join(case, "monitor.json")): z.write(os.path.join(case, "monitor.json"), f"stirred/cases/{name}/monitor.json")
            for f in sorted(glob.glob(os.path.join(case, "log.*"))):
                data = open(f, "rb").read() if not f.endswith(".gz") else gzip.open(f).read()
                z.writestr(f"stirred/cases/{name}/{os.path.basename(f).replace('.gz', '')}.gz", gzip.compress(data))
    shutil.copy(os.path.join(HERE, "stirred_appendix.py"), os.path.join(CODE, "stirred_appendix.py"))
    print(out, round(os.path.getsize(out) / 1e6, 2), "MB")


if __name__ == "__main__":
    main()
