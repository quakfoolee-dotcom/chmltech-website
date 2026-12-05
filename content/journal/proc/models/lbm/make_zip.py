"""Build the downloads of the browser lattice Boltzmann paper (Chmltech Online Journal, Vol. 106, Issue 27):
assets/journal/code/chmltech-lbm-browser-solver.zip (engine copy, cases, runner, summary, run outputs, results, README)
and assets/journal/code/lbm_appendix.js. Unzipped anywhere, `python3 summarise.py` rebuilds results.json from out/."""
import glob, os, shutil, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", ".."))
CODE = os.path.join(ROOT, "assets", "journal", "code")
FILES = ["lbm.js", "spectrum.js", "cases.js", "run.py", "browser_perf.py", "summarise.py", "results_md.py", "lbm_appendix.js",
         "make_zip.py", "results.json", "RESULTS.md", "README.md"]
P3 = os.path.join(ROOT, "content", "cfd", "part3", "results.json")


def main():
    os.makedirs(CODE, exist_ok=True)
    out = os.path.join(CODE, "chmltech-lbm-browser-solver.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(ROOT, "assets", "js", "cfd-lbm.js"), "lbm/cfd-lbm.js")
        for f in FILES: z.write(os.path.join(HERE, f), f"lbm/{f}")
        z.write(P3, "lbm/part3_results.json")
        for f in sorted(glob.glob(os.path.join(HERE, "out", "*.json"))): z.write(f, f"lbm/out/{os.path.basename(f)}")
    shutil.copy(os.path.join(HERE, "lbm_appendix.js"), os.path.join(CODE, "lbm_appendix.js"))
    print(out, round(os.path.getsize(out) / 1e6, 2), "MB")


if __name__ == "__main__":
    main()
