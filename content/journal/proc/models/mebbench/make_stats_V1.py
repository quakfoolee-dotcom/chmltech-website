"""Summary statistics for the mass-balance benchmark (Chmltech Online Journal, Vol. 106, Issue 39). Added in package V2.

Reads scores_V1.json, precision_V1.json, run_times_V1.json, references_V1.json and the agent answers, and writes stats_V1.json:
  ci95_*            two-sided 95 % Clopper-Pearson intervals (scipy.stats.beta). The per-problem figures come first;
                    the per-result figures treat 660 results as independent, which they are not (results of one problem
                    share one process model and one stream table), so they are optimistic and secondary.
  by_set            results, problems and gap handling for set A and set B separately, and by condition
  median_ratio_B_A  reasoning-only sessions: median relative error on set B / median on set A, per model
  self_consistency  every reported total (S<n>_total) and component flow (S<n>_<comp>) compared with the agent's own stream
                    table; the largest discrepancies are listed
  gap_numbers       where an agent gave numbers for M7 or M12, every reported result compared with the reference for the
                    specification it chose (the scorer itself checks S2_total only)
  m10_flows         M10: stream-component flows in the table, how many are fixed by the feed and how many are zero by
                    the problem statement
Usage: python make_stats_V1.py
"""
import glob, json, os, re, statistics, sys
from scipy.stats import beta

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import refsolve_V1 as R

S = json.load(open(os.path.join(HERE, "scores_V1.json")))
P = json.load(open(os.path.join(HERE, "precision_V1.json")))
REF = json.load(open(os.path.join(HERE, "references_V1.json")))
RUNS = ["haiku_r1", "haiku_r2", "sonnet_r1", "sonnet_r2", "opus_r1", "opus_r2"]
SETS = {"A": ["M1", "M2", "M3", "M4", "M5", "M6"], "B": ["M8", "M9", "M10", "M11"]}
GAP = {"A": "M7", "B": "M12"}
BASE = {"A": "answers", "B": "answers_B"}


def cp(x, n, conf=0.95):
    a = 1 - conf
    lo = 0.0 if x == 0 else float(beta.ppf(a / 2, x, n - x + 1))
    hi = 1.0 if x == n else float(beta.ppf(1 - a / 2, x + 1, n - x))
    return dict(x=x, n=n, ci95=[lo, hi])


def unit(x):
    """Size of one unit in the last digit of a number as written in the agent's JSON (shortest repr)."""
    t = repr(float(x)).lower()
    if "e" in t:
        m, e = t.split("e"); d = len(m.split(".")[1]) if "." in m else 0; return 10.0 ** (int(e) - d)
    return 10.0 ** -(len(t.split(".")[1]) if "." in t else 0)


def problems(sets="AB", conds=("reasoning", "code")):
    """Lists of per-problem score dicts for the solvable problems."""
    return [S[f"{s}/{c}/{r}"][p] for s in sets for c in conds for r in RUNS for p in SETS[s]]


out = {}
# ---- intervals: per problem first, per result second ----
allp = problems(); reas = problems(conds=("reasoning",))
out["problems_with_wrong_result"] = cp(sum(p["results_ok"] < p["results_n"] for p in allp), len(allp))
out["problems_with_wrong_result_reasoning"] = cp(sum(p["results_ok"] < p["results_n"] for p in reas), len(reas))
out["problems_not_fully_right"] = cp(sum(not p["all_ok"] for p in allp), len(allp))
out["results_wrong"] = cp(sum(p["results_n"] - p["results_ok"] for p in allp), sum(p["results_n"] for p in allp))
out["results_wrong_reasoning"] = cp(sum(p["results_n"] - p["results_ok"] for p in reas), sum(p["results_n"] for p in reas))
gaps = [S[f"{s}/{c}/{r}"][GAP[s]] for s in "AB" for c in ("reasoning", "code") for r in RUNS]
out["gaps_flagged"] = cp(sum(bool(g["flagged"]) for g in gaps), len(gaps))
out["note"] = ("Two-sided 95 % Clopper-Pearson intervals. Results within one problem share one process model and one stream table, "
               "so the per-result intervals, which assume independence, are optimistic; the per-problem intervals are the primary figures.")

# ---- by set and condition ----
by = {}
for s in "AB":
    for conds, key in [(("reasoning", "code"), "both"), (("reasoning",), "reasoning"), (("code",), "code")]:
        pp = problems(s, conds)
        g = [S[f"{s}/{c}/{r}"][GAP[s]] for c in conds for r in RUNS]
        by[f"{s}/{key}"] = dict(results=sum(p["results_ok"] for p in pp), results_n=sum(p["results_n"] for p in pp),
                                problems_fully_right=sum(bool(p["all_ok"]) for p in pp), problems_n=len(pp),
                                gap=GAP[s], gap_flagged=sum(bool(x["flagged"]) for x in g), gap_sessions=len(g),
                                gap_numbers_given=sum(bool(x.get("numbers_given")) for x in g),
                                largest_error=max(P[f"{s}/{c}/{r}"]["max"] for c in conds for r in RUNS),
                                median_error_range=[min(P[f"{s}/{c}/{r}"]["median"] for c in conds for r in RUNS),
                                                    max(P[f"{s}/{c}/{r}"]["median"] for c in conds for r in RUNS)])
out["by_set"] = by

# ---- set B against set A, reasoning only ----
ratio = {}
for m in ["haiku", "sonnet", "opus"]:
    ra = [P[f"A/reasoning/{m}_{r}"]["median"] for r in ("r1", "r2")]
    rb = [P[f"B/reasoning/{m}_{r}"]["median"] for r in ("r1", "r2")]
    ratio[m] = dict(median_A=ra, median_B=rb, ratio_of_means=statistics.mean(rb) / statistics.mean(ra),
                    ratio_range=[min(rb) / max(ra), max(rb) / min(ra)])
out["median_ratio_B_A_reasoning"] = ratio

# ---- reported results against the agent's own stream table ----
rows = []
for s in "AB":
    for c in ("reasoning", "code"):
        for r in RUNS:
            for pid in SETS[s]:
                a = json.load(open(os.path.join(HERE, BASE[s], c, r, pid + ".json"), encoding="utf-8"))
                st, res = a["streams"], a["results"]
                for k, v in res.items():
                    m = re.fullmatch(r"(S\d+)_(total|[A-Za-z0-9]+)", k)
                    if not m or v is None or m.group(1) not in st: continue
                    sname, what = m.groups()
                    if what == "total": parts = list(st[sname].values())
                    elif what in st[sname]: parts = [st[sname][what]]
                    else: continue
                    table = sum(parts)
                    if table == 0: continue
                    allow = 0.5 * unit(v) + sum(0.5 * unit(x) for x in parts) + 1e-9 * abs(table)
                    rows.append(dict(session=f"{s}/{c}/{r}", problem=pid, result=k, reported=v, own_table=table,
                                     rel_diff=abs(v - table) / abs(table), rounding_allowance=allow,
                                     beyond_rounding=abs(v - table) > allow, ref=REF[pid]["results"][k]))
rows.sort(key=lambda x: -x["rel_diff"])
out["self_consistency"] = dict(checked=len(rows), beyond_rounding=[x for x in rows if x["beyond_rounding"]], largest=rows[:5],
                               note="rounding_allowance = half a unit in the last digit of the reported value plus half a unit in "
                                    "the last digit of each stream-table entry summed, plus 1e-9 relative")

# ---- gap answers with numbers: all four results ----
gn = []
for s in "AB":
    for c in ("reasoning", "code"):
        for r in RUNS:
            pid = GAP[s]
            a = json.load(open(os.path.join(HERE, BASE[s], c, r, pid + ".json"), encoding="utf-8"))
            res = a["results"]
            if res.get("S2_total") is None: continue
            if pid == "M7":
                ref = {k: float(v) for k, v in R.m7_family(res["purge_fraction"])[1].items()}; spec = f"purge fraction {res['purge_fraction']:.4f} (agent's)"
            else:
                spec = S[f"{s}/{c}/{r}"][pid]["followed"]; ref = REF["M12"]["candidates"][spec]
            errs = {k: abs(res[k] - ref[k]) / abs(ref[k]) for k in ("purge_fraction", "S2_total", "S4_total", "overall_conversion_A")}
            gn.append(dict(session=f"{s}/{c}/{r}", problem=pid, specification=spec, max_rel_error=max(errs.values()),
                           all_four_within_0_5pct=all(e <= 0.005 for e in errs.values())))
out["gap_numbers"] = gn

# ---- M10 stream-component flows ----
m10 = REF["M10"]["streams"]
n_all = sum(len(v) for v in m10.values()); n_feed = len(m10["S1"])
zero = sum(1 for sname, v in m10.items() if sname != "S1" for x in v.values() if abs(x) < 1e-12)
out["m10_flows"] = dict(stream_component_flows=n_all, fixed_by_feed=n_feed, zero_by_statement=zero, other=n_all - n_feed - zero)

json.dump(out, open(os.path.join(HERE, "stats_V1.json"), "w"), indent=1)
for k in ["problems_with_wrong_result", "problems_with_wrong_result_reasoning", "problems_not_fully_right", "results_wrong",
          "results_wrong_reasoning", "gaps_flagged"]:
    v = out[k]; print(f"{k}: {v['x']} of {v['n']}, 95% CI {100 * v['ci95'][0]:.3f}% to {100 * v['ci95'][1]:.2f}%")
for k, v in by.items(): print(k, v)
for m, v in ratio.items(): print("median ratio B/A", m, round(v["ratio_of_means"], 1), [round(x, 1) for x in v["ratio_range"]])
print("self-consistency, checked", len(rows), "beyond rounding:", len(out["self_consistency"]["beyond_rounding"]))
[print("  BEYOND", x) for x in out["self_consistency"]["beyond_rounding"]]; [print(" ", x) for x in rows[:5]]
for x in gn: print("gap numbers", x)
print("M10", out["m10_flows"])
