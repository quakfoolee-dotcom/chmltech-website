"""Build the downloads of the CFD digital twin paper: assets/journal/code/chmltech-graphene-oxide-digital-twin-model.zip
and gocfdtwin_appendix.py. The zip holds the scripts, the virtual-plant C source, the new flow case's set-up (no mesh or
solution), twin_models.npz, the compact truth of every batch (truth_compact/), the estimator study caches (est/), the
model-development results, demonstration signals, results.json, RESULTS.md, a copy of the paper module and README.md.
Unzipped anywhere, `python3 -I summarise.py` is not rerunnable without the full truth files, but
`python3 -I verify_numbers.py` rechecks the printed numbers and `python3 gocfdtwin_appendix.py demo_signals_F2.csv` runs the twin."""
import glob, os, shutil, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "assets", "journal", "code"))
ZIP = "chmltech-graphene-oxide-digital-twin-model.zip"
SCRIPTS = ["plant.py", "batches.py", "twin.py", "evaluate.py", "studies.py", "structcheck.py", "devstudy.py", "fields.py", "compact.py",
           "export_twin.py", "summarise.py", "verify_numbers.py", "make_zip.py", "gocfdtwin_appendix.py", "energy.py", "foamio.py", "geom.py",
           "props.py", "heat.py", "case.py", "mesh.py", "run.py", "pimple.py", "flowqueue.py", "twin_models.npz", "demo_signals_F2.csv",
           "demo_signals_S1.csv", "results.json", "RESULTS.md", "README.md", "PREREGISTRATION.md", "study_dev.json", "study_main.json", "study_alarms.json",
           "study_layout.json", "study_sensor.json", "study_tenl.json", "study_runtime.json", "src/plant.c"]


def main():
    out = os.path.join(CODE, ZIP)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for s in SCRIPTS:
            if os.path.exists(os.path.join(HERE, s)): z.write(os.path.join(HERE, s), f"gocfdtwin/{s}")
        z.write(os.path.join(HERE, "..", "..", "paper_v106_i67.py"), "gocfdtwin/paper_v106_i67.py")
        for f in sorted(glob.glob(os.path.join(HERE, "truth_compact", "*.npz")) + glob.glob(os.path.join(HERE, "est", "*.json"))):
            z.write(f, f"gocfdtwin/{os.path.relpath(f, HERE)}")
        for case in sorted(glob.glob(os.path.join(HERE, "cases", "*"))):
            n = os.path.basename(case)
            for f in sorted(glob.glob(os.path.join(case, "system", "*")) + glob.glob(os.path.join(case, "0.orig", "*")) +
                            [x for x in glob.glob(os.path.join(case, "constant", "*")) if os.path.isfile(x)]):
                z.write(f, f"gocfdtwin/cases/{n}/{os.path.relpath(f, case)}")
            for f in ("meta.json", "flow_status.json", "run_status.json", "avg/avg.json"):
                if os.path.exists(os.path.join(case, f)): z.write(os.path.join(case, f), f"gocfdtwin/cases/{n}/{f}")
    shutil.copy(os.path.join(HERE, "gocfdtwin_appendix.py"), os.path.join(CODE, "gocfdtwin_appendix.py"))
    print(out, f"{os.path.getsize(out) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
