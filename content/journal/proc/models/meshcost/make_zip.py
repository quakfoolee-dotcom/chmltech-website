"""Build the download for Issue 31: assets/journal/code/chmltech-mesh-accuracy-per-hour.zip, and copy the appendix
script to assets/journal/code/meshcost_appendix.py.

The zip holds the study model (meshcost/), the parts of the Issue 26 jacket model and the Issue 24 reactor model that
it reuses (jacket/, stirred/; scripts only), every case's set-up, small result files and gzipped solver logs (no meshes or solved fields),
results.json and RESULTS.md, and the desktop package (desktop/): the finest meshes, set up to run on your own PC.
In a clean unzip, `cd meshcost && python3 summarise.py` rebuilds results.json from the shipped per-case files.

Usage: python3 -I make_zip.py"""
import glob, json, os, shutil, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
MODELS = os.path.dirname(HERE)
CODE = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "assets", "journal", "code"))
OUT = os.path.join(CODE, "chmltech-mesh-accuracy-per-hour.zip")
TOP = "chmltech-mesh-accuracy-per-hour"
FIXED = (2026, 12, 5, 0, 0, 0)
MESHCOST = ["README_download.md", "cavity.py", "halfpipe.py", "gci.py", "summarise.py", "thermal_time.py", "queue.sh", "reactor_xfine.py",
            "meshcost_appendix.py", "results.json", "RESULTS.md", "jacket_context.json", "stirred_mesh_study.json", "desktop_cells.json", "mem.json", "mem_probe.py", "verify_numbers.py", "results_md.py"]
JACKET = ["case.py", "meshes.py", "jacket.py", "run.py", "post.py", "thermal.py", "foamio.py", "post_values.json"]
STIRRED = ["case.py", "geometry.py", "mesh.py", "reactor.py", "run.py", "post.py", "foamio.py", "runqueue.py", "post_values.json", "README.md"]
CASE_FILES = ["case.json", "run.json", "post.json", "status.json", "monitor.json", "thermal_time.json", "log.checkMesh"]


def add(z, arc, data):
    zi = zipfile.ZipInfo(f"{TOP}/{arc}", FIXED); zi.compress_type = zipfile.ZIP_DEFLATED
    zi.external_attr = (0o755 if arc.endswith(".sh") else 0o644) << 16
    z.writestr(zi, data)


def main():
    # context files so summarise.py runs without the Issue 24 and 26 result files
    jr = json.load(open(os.path.join(MODELS, "jacket", "results.json"), encoding="utf-8"))
    json.dump(dict(mesh_study=jr["mesh_study"], correlations=jr["correlations"]), open(os.path.join(HERE, "jacket_context.json"), "w"), indent=1)
    sr = json.load(open(os.path.join(MODELS, "stirred", "results.json"), encoding="utf-8"))
    json.dump(sr["mesh_study"], open(os.path.join(HERE, "stirred_mesh_study.json"), "w"), indent=1)
    os.makedirs(CODE, exist_ok=True)
    with zipfile.ZipFile(OUT, "w") as z:
        for f in MESHCOST:
            add(z, "README.md" if f == "README_download.md" else f"meshcost/{f}", open(os.path.join(HERE, f), "rb").read())
        for f in JACKET: add(z, f"jacket/{f}", open(os.path.join(MODELS, "jacket", f), "rb").read())
        for f in STIRRED: add(z, f"stirred/{f}", open(os.path.join(MODELS, "stirred", f), "rb").read())
        for d in sorted(glob.glob(os.path.join(HERE, "cases", "*"))):
            nm = os.path.basename(d)
            for f in CASE_FILES:
                p = os.path.join(d, f)
                if os.path.exists(p): add(z, f"meshcost/cases/{nm}/{f}", open(p, "rb").read())
            for p in sorted(glob.glob(os.path.join(d, "log.simpleFoam.*.gz")) + glob.glob(os.path.join(d, "log.seg*.gz"))):
                add(z, f"meshcost/cases/{nm}/{os.path.basename(p)}", open(p, "rb").read())     # solver logs, gzipped
            for sub in ("system", "constant"):
                for p in sorted(glob.glob(os.path.join(d, sub, "*"))):
                    if os.path.isfile(p): add(z, f"meshcost/cases/{nm}/{sub}/{os.path.basename(p)}", open(p, "rb").read())
            for sub in ("0", "0.orig"):
                for p in sorted(glob.glob(os.path.join(d, sub, "*"))):
                    if os.path.isfile(p) and os.path.getsize(p) < 200000: add(z, f"meshcost/cases/{nm}/{sub}/{os.path.basename(p)}", open(p, "rb").read())
        for f in sorted(os.listdir(os.path.join(HERE, "desktop"))):
            add(z, f"desktop/{f}", open(os.path.join(HERE, "desktop", f), "rb").read())
    shutil.copyfile(os.path.join(HERE, "meshcost_appendix.py"), os.path.join(CODE, "meshcost_appendix.py"))
    print(OUT, f"{os.path.getsize(OUT) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
