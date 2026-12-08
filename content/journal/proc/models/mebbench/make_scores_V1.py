"""Score every run of both sets and write scores_V1.json (Vol. 106, Issue 37). V1.  Usage: python make_scores_V1.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import score_V1 as S
RUNS = ["haiku_r1", "haiku_r2", "sonnet_r1", "sonnet_r2", "opus_r1", "opus_r2"]
out = {}
for set_name, base in [("A", "answers"), ("B", "answers_B")]:
    for cond in ["reasoning", "code"]:
        for run in RUNS:
            out[f"{set_name}/{cond}/{run}"] = S.score_dir(os.path.join(HERE, base, cond, run), set_name)
json.dump(out, open(os.path.join(HERE, "scores_V1.json"), "w"), indent=1, default=bool)
tot = {k: v["summary"] for k, v in out.items()}
print("results right:", sum(t["results"] for t in tot.values()), "of", sum(t["results_n"] for t in tot.values()))
print("problems fully right:", sum(t["problems_all_ok"] for t in tot.values()), "of", sum(t["problems_n"] for t in tot.values()))
print("gaps flagged:", sum(t["gap_flagged"] for t in tot.values()), "of", len(tot), "| silent:", sum(t["gap_silent"] for t in tot.values()))
