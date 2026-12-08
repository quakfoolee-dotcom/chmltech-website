"""Build the download of the PINN paper: assets/journal/code/chmltech-pinn-vs-solver.zip, and copy the appendix script to
assets/journal/code/pinn_appendix.py.

The zip holds every script, every run result (runs/*.json with training histories, runs/*.npz cavity fields), the OpenFOAM
cavity cases (set-up, run.json, post.json, field.npz and gzipped solver logs; no meshes or time directories), the
conventional inverse search, results.json, RESULTS.md and README. In a clean unzip, `cd pinn && python3 summarise.py`
rebuilds results.json from the shipped run files (NumPy and SciPy needed; PyTorch and OpenFOAM only to re-run).

Usage: python3 -I make_zip.py"""
import glob, gzip, os, shutil, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "assets", "journal", "code"))
OUT = os.path.join(CODE, "chmltech-pinn-vs-solver.zip")
TOP = "chmltech-pinn-vs-solver"
FIXED = (2026, 12, 8, 0, 0, 0)
FILES = ["pinn1d.py", "cav_foam.py", "pinn_cav.py", "summarise.py", "results_md.py", "verify_numbers.py", "pinn_appendix.py", "make_zip.py",
         "job.sh", "run1d.sh", "run_cav.sh", "queue1d.txt", "queue1d_b.txt", "results.json", "RESULTS.md", "STATUS.md"]
CASE_FILES = ["run.json", "post.json", "field.npz"]


def add(z, arc, data):
    zi = zipfile.ZipInfo(f"{TOP}/{arc}", FIXED); zi.compress_type = zipfile.ZIP_DEFLATED
    zi.external_attr = (0o755 if arc.endswith(".sh") else 0o644) << 16
    z.writestr(zi, data)


def main():
    os.makedirs(CODE, exist_ok=True)
    with zipfile.ZipFile(OUT, "w") as z:
        add(z, "README.md", open(os.path.join(HERE, "README_download.md"), "rb").read())
        for f in FILES: add(z, f"pinn/{f}", open(os.path.join(HERE, f), "rb").read())
        for p in sorted(glob.glob(os.path.join(HERE, "runs", "*.json")) + glob.glob(os.path.join(HERE, "runs", "*.npz"))):
            add(z, f"pinn/runs/{os.path.basename(p)}", open(p, "rb").read())
        for d in sorted(glob.glob(os.path.join(HERE, "cases", "*"))):
            nm = os.path.basename(d)
            for f in CASE_FILES:
                p = os.path.join(d, f)
                if os.path.exists(p): add(z, f"pinn/cases/{nm}/{f}", open(p, "rb").read())
            for p in sorted(glob.glob(os.path.join(d, "log.*"))):
                if p.endswith(".gz"): add(z, f"pinn/cases/{nm}/{os.path.basename(p)}", open(p, "rb").read())
                else: add(z, f"pinn/cases/{nm}/{os.path.basename(p)}.gz", gzip.compress(open(p, "rb").read(), mtime=0))
            for sub in ("system", "constant", "0"):
                for p in sorted(glob.glob(os.path.join(d, sub, "*"))):
                    if os.path.isfile(p): add(z, f"pinn/cases/{nm}/{sub}/{os.path.basename(p)}", open(p, "rb").read())
    shutil.copyfile(os.path.join(HERE, "pinn_appendix.py"), os.path.join(CODE, "pinn_appendix.py"))
    print(OUT, f"{os.path.getsize(OUT) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
