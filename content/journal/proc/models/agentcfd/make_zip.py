"""Build the trial package for download: assets/journal/code/chmltech-agent-cfd-trial.zip, and copy the appendix script
to assets/journal/code/agentcfd_appendix.py. The solver logs and case folders of the attempts are not included (they
run to gigabytes); each attempt's report.md, answer.json and review.json are.

Usage: python3 -I make_zip.py [trials_root]"""
import os, shutil, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/agentcfd-trials"
CODE = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "assets", "journal", "code"))
OUT = os.path.join(CODE, "chmltech-agent-cfd-trial.zip")
TOP = "chmltech-agent-cfd-trial"
FILES = ["README_download.md", "rubric.md", "reference.json", "TRIALS.md", "score.py", "scores.json", "scores_auto.json", "trials.json", "facts.json",
         "logcheck.json", "logcheck.py", "summarise.py", "results.json", "RESULTS.md", "REVIEW.md", "agentcfd_appendix.py"]
TASKS = ["T1_laminar_pipe", "T2_cavity", "T3_backstep", "T4_rough_pipe", "T5_halfpipe"]
FIXED = (2026, 12, 5, 0, 0, 0)   # fixed timestamps, so the zip is the same each time it is built


def add(z, arc, data):
    zi = zipfile.ZipInfo(f"{TOP}/{arc}", FIXED); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
    z.writestr(zi, data)


def main():
    os.makedirs(CODE, exist_ok=True)
    with zipfile.ZipFile(OUT, "w") as z:
        for f in FILES:
            arc = "README.md" if f == "README_download.md" else f
            add(z, arc, open(os.path.join(HERE, f), "rb").read())
        for t in TASKS:
            add(z, f"tasks/{t}.md", open(os.path.join(HERE, "tasks", t + ".md"), "rb").read())
            for a in ("a1", "a2", "a3"):
                for f in ("report.md", "answer.json", "review.json"):
                    add(z, f"attempts/{t}/{a}/{f}", open(os.path.join(ROOT, t, a, f), "rb").read())
    shutil.copyfile(os.path.join(HERE, "agentcfd_appendix.py"), os.path.join(CODE, "agentcfd_appendix.py"))
    print(OUT, f"{os.path.getsize(OUT) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
