"""Write RESULTS.md: every value the paper (Vol. 106, Issue 31) fills into its text, with where it comes from in
results.json. Needs the paper source (content/journal/proc/paper_v106_i31.py); skip in the standalone download.
Usage: python3 results_md.py"""
import importlib.util, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("p30", os.path.join(HERE, "..", "..", "paper_v106_i31.py"))
P = importlib.util.module_from_spec(sp); sp.loader.exec_module(P)
SRC = [(r"^(lu|gw|up)\d+_", "cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells"),
       (r"^(lu|gw|up)_p", "cavity.orders.<family> (observed order from the true error of successive meshes)"),
       (r"^(lu|gw|up)_alpha", "cavity.cost_fit.<family>.slope (CPU ∝ cells^α, meshes of 80² and finer)"),
       (r"^(gw|lu|up)_(1|5|10)$|^gw_lu_1", "summary.cost_rows (cavity.cpu_for, or projected)"),
       (r"^(jh|rn)_", "summary.cost_rows (interpolated, or projected beyond the finest mesh)"),
       (r"^cov_|^miss_", "cavity.coverage and cavity.triplets (GCI against the true error)"),
       (r"^(lu|gw|up)_f|^(lu|gw)_ext", "cavity.triplets, finest triplet of the family (u min)"),
       (r"^(lu|gw)_study|^lu_study_pct", "cavity.study_cost"),
       (r"^hp", "halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit"),
       (r"^w_", "halfpipe.W and halfpipe.first_cell_fit"),
       (r"^rx_", "reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit"),
       (r"^dk_|^desk", "desktop_plan"),
       (r"^rep", "cavity.families.lu[80, 160].cpu_s against Part 3's 6.29 s and 86.67 s"),
       (r"^cost3d|^lu_step", "2^(D·α/p) with D = 3, p = 1 (reactor α); 4^α (uniform cavity α)"),
       (r"^ref_|^nmax", "cavity.reference; largest mesh run"),
       (r".*", "results.json")]
lines = ["# Values in the paper (Vol. 106, Issue 31) and their sources", "",
         "Every `<<name>>` in paper_v106_i31.py is filled from results.json (summarise.py) as below. Rows with long",
         "table text are shortened.", "", "| Name | Value | Source |", "|---|---|---|"]
for k in sorted(P.V):
    v = str(P.V[k]).replace("\n", " ").replace("|", "/")
    if len(v) > 90: v = v[:87] + "..."
    src = next(s for pat, s in SRC if re.search(pat, k))
    lines.append(f"| `{k}` | {v} | {src} |")
open(os.path.join(HERE, "RESULTS.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("RESULTS.md:", len(P.V), "values")
