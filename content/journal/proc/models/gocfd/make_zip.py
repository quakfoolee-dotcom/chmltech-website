"""Build the downloads of the graphene oxide oxidation CFD paper: assets/journal/code/chmltech-graphene-oxide-oxidation-cfd-model.zip
and gocfd_appendix.py. The zip holds the scripts, the temperature solver's C source, every flow case's set-up (dictionaries,
initial fields, meta.json, run and flow status, averaging summary; no mesh, solution or averaged fluxes, which the scripts
regenerate), the energy-study cache (studies/*.json and the solver's time series, no binary fields), the study results,
results.json, RESULTS.md, a copy of the paper module and README.md. Unzipped anywhere, `python3 -I summarise.py` rebuilds
results.json byte for byte and `python3 -I verify_numbers.py` rechecks the printed numbers."""
import glob, os, shutil, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "assets", "journal", "code"))
ZIP = "chmltech-graphene-oxide-oxidation-cfd-model.zip"
SCRIPTS = ["props.py", "geom.py", "lumped.py", "stepA_variants.py", "case.py", "mesh.py", "run.py", "pimple.py", "flowqueue.py", "foamio.py", "energy.py",
           "validate.py", "heat.py", "studies.py", "summarise.py", "fields.py", "paper_issue.py", "verify_numbers.py", "make_zip.py",
           "gocfd_appendix_template.py", "gocfd_appendix.py", "le2023_trace.json", "lumped_le2023.json", "lumped_stepA_variants.json", "validation.json",
           "results_lab.json", "results_scale.json", "results_check.json", "results_quench.json", "results.json", "RESULTS.md", "README.md",
           "STATUS.md", "src/energy.c"]


def main():
    out = os.path.join(CODE, ZIP)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for s in SCRIPTS:
            if os.path.exists(os.path.join(HERE, s)): z.write(os.path.join(HERE, s), f"gocfd/{s}")
        z.write(os.path.join(HERE, "..", "..", "paper_v106_i66.py"), "gocfd/paper_v106_i66.py")
        for case in sorted(glob.glob(os.path.join(HERE, "cases", "*"))):
            n = os.path.basename(case)
            for f in sorted(glob.glob(os.path.join(case, "system", "*")) + glob.glob(os.path.join(case, "0.orig", "*")) +
                            [x for x in glob.glob(os.path.join(case, "constant", "*")) if os.path.isfile(x)]):
                z.write(f, f"gocfd/cases/{n}/{os.path.relpath(f, case)}")
            for f in ("meta.json", "flow_status.json", "run_status.json", "avg/avg.json"):
                if os.path.exists(os.path.join(case, f)): z.write(os.path.join(case, f), f"gocfd/cases/{n}/{f}")
        for f in sorted(glob.glob(os.path.join(HERE, "studies", "*.json")) + glob.glob(os.path.join(HERE, "studies", "*_ts.csv"))):
            z.write(f, f"gocfd/studies/{os.path.basename(f)}")
    shutil.copy(os.path.join(HERE, "gocfd_appendix.py"), os.path.join(CODE, "gocfd_appendix.py"))
    print(out, f"{os.path.getsize(out) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
