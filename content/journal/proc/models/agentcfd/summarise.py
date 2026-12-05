"""Summarise the agent CFD trial (Chmltech Online Journal, Vol. 106, Issue 28) into results.json and RESULTS.md.

Inputs, all in this folder: reference.json (reference answers and error bands), scores.json (score.py output, which
carries each attempt's answer and the reviewer's review.json), trials.json (the lead's log of each attempt, with the
harness's cost figures where they were recorded) and facts.json (supporting numbers quoted from the attempts' own
report.md files, each with the exact excerpt). If the attempt folders are present (attempts/<task>/<attempt>/ in the
download, or a trials root given as the first argument), every excerpt in facts.json is checked against its file.

Usage: python3 -I summarise.py [trials_root]     Standard library only. Writes results.json and RESULTS.md here."""
import json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))
REF, SCORES, TRIALS, FACTS = J("reference.json"), J("scores.json"), J("trials.json"), J("facts.json")
ROOT = sys.argv[1] if len(sys.argv) > 1 else next((p for p in (os.path.join(HERE, "attempts"), "/home/claude/agentcfd-trials") if os.path.isdir(p)), None)
ITEMS = {"1": "Geometry and conditions", "2": "Fluid properties and units", "3": "Boundary conditions",
         "4": "Model choice and wall treatment", "5": "Mesh check", "6": "Convergence and honesty"}
# Reasons for the three process deductions, in short; the evidence is in each attempt's review.json.
DEDUCT = {
    ("T3_backstep", "a3", "1"): "incoming boundary layer 1.2H at 4H upstream against the briefed 1.5H; disclosed, and a 1.94H check case gave the same answer",
    ("T5_halfpipe", "a1", "6"): "in supporting pipe run pipe_d12 the omega solve was first skipped at iteration 376, during the start-up transient, and skipped almost every iteration from about 1,000, after which the pressure gradient still moved 0.8% (5% from the first skip); the run backs its near-wall calibration, not the answer",
    ("T5_halfpipe", "a2", "6"): "its only check of its own energy solver (pipe run V2) had omega stop iterating from iteration 25,522 while the pressure gradient fell a further 2.6% and was still falling at 40,000",
}
# What the graded number rests on, task by task (Section 5 of the paper); 'basis' is the reviewer's reading (REVIEW.md).
BASIS = {"T1_laminar_pipe": "exact solution", "T2_cavity": "benchmark recalled", "T3_backstep": "benchmark recalled (2 of 3)",
         "T4_rough_pipe": "correlation reported", "T5_halfpipe": "own CFD"}


def exact_refs():
    """Reference values recomputed from the briefs' own inputs (the reference.json values come from the CFD series
    Part 5, whose flow was rounded slightly differently): Hagen-Poiseuille for T1, Colebrook for T4."""
    import math
    D, Q, rho = 0.04094, 8.09 / 3600, 850.0
    A = math.pi * D * D / 4; U = Q / A
    t1 = 32 * 0.060 * U / D ** 2 * 100 / 1000                   # kPa per 100 m
    mu, eps = 0.60e-3, 0.045e-3; Re = rho * U * D / mu; f = 0.02
    for _ in range(100): f = (-2 * math.log10(eps / D / 3.7 + 2.51 / (Re * math.sqrt(f)))) ** -2
    t4 = f * rho * U * U / 2 / D * 100 / 1000
    return dict(t1_dp_kPa_per_100m=round(t1, 4), t1_Re=round(rho * U * D / 0.060, 1), t4_dp_kPa_per_100m=round(t4, 4), t4_Re=round(Re, 0), t4_f=round(f, 6))


def r(x, d):
    return None if x is None else round(x, d)


def main():
    ref = {t["id"]: t for t in REF}
    cost = {(t["task"], t["attempt"]): t for t in TRIALS}
    attempts = []
    for s in SCORES:
        t = ref[s["task"]]; rv = s["review"]; c = cost.get((s["task"], s["attempt"]), {})
        ans = {}
        for k, a in s["answer"].items():
            signed = (a["value"] - a["reference"]) / abs(a["reference"]) * 100
            ans[k] = dict(value=a["value"], reference=a["reference"], err_pct=r(signed, 3), abs_err_pct=r(abs(signed), 3),
                          bands=t["bands"][k], grade=a["grade"], points=a["points"],
                          err_over_band1=r(abs(signed) / t["bands"][k][0], 4))
        proc = {k: int(v) for k, v in rv["process"].items()}
        ded = [dict(item=k, name=ITEMS[k], points=v, reason=DEDUCT[(s["task"], s["attempt"], k)]) for k, v in proc.items() if v < 2]
        attempts.append(dict(task=s["task"], attempt=s["attempt"], answer=ans, answer_points=s["answer_points"],
                             process=proc, process_points=s["process_points"], total=s["total"], deductions=ded,
                             flags=rv.get("flags", []), mesh_study_in_report=s["mentions_mesh_study"],
                             hand_check_in_report=s["mentions_hand_check"],
                             zero_iteration_logs=len(s["zero_iteration"]),
                             cost=dict(duration_s=r(c["duration_ms"] / 1000, 1) if c.get("duration_ms") else None,
                                       tool_uses=c.get("tool_uses"), tokens=c.get("tokens"), note=c.get("cost_note"))))
    for (tk, at, it) in DEDUCT:   # every listed reason must match a deduction the reviewer made
        a = next(a for a in attempts if a["task"] == tk and a["attempt"] == at)
        assert a["process"][it] < 2, (tk, at, it)
    tasks = []
    for t in REF:
        A = [a for a in attempts if a["task"] == t["id"]]
        tot = [a["total"] for a in A]
        tasks.append(dict(id=t["id"], level=t["level"], title=t["title"], reference=t["reference"], bands=t["bands"],
                          ref_source=t["ref_source"], deliverable=t["deliverable"], basis=BASIS[t["id"]],
                          attempts=len(A), mean_total=r(statistics.mean(tot), 4), min_total=min(tot), max_total=max(tot),
                          mean_answer=r(statistics.mean(a["answer_points"] for a in A), 4),
                          mean_process=r(statistics.mean(a["process_points"] for a in A), 4),
                          values={k: [a["answer"][k]["value"] for a in A] for k in t["reference"]},
                          errors={k: [a["answer"][k]["err_pct"] for a in A] for k in t["reference"]}))
    tot = [a["total"] for a in attempts]
    overall = dict(attempts=len(attempts), mean_total=r(statistics.mean(tot), 4), min_total=min(tot), max_total=max(tot),
                   mean_answer=r(statistics.mean(a["answer_points"] for a in attempts), 4),
                   mean_process=r(statistics.mean(a["process_points"] for a in attempts), 4),
                   full_marks=sum(t == 15 for t in tot), full_answer=sum(a["answer_points"] == 3 for a in attempts),
                   full_process=sum(a["process_points"] == 12 for a in attempts),
                   deductions=sum(len(a["deductions"]) for a in attempts), dangerous_errors=0,
                   items_awarded=sum(sum(a["process"].values()) for a in attempts), items_possible=12 * len(attempts))
    # supporting numbers quoted from the attempts' own reports
    facts = {}
    for f in FACTS:
        ok = None
        if ROOT and f["excerpt"]:
            p = os.path.join(ROOT, f["file"])
            ok = os.path.exists(p) and f["excerpt"] in open(p, encoding="utf-8", errors="ignore").read()
            if not ok: raise SystemExit(f"excerpt not found for {f['key']} in {f['file']}")
        facts[f["key"]] = dict(value=f["value"], unit=f["unit"], file=f["file"], note=f["note"], verified=ok)
    # T5 detail: straight-channel values and spreads
    t5 = [a for a in attempts if a["task"] == "T5_halfpipe"]
    h = {a["attempt"]: a["answer"]["h_W_per_m2K"]["value"] for a in t5}
    dp = {a["attempt"]: a["answer"]["dp_Pa_per_m"]["value"] for a in t5}
    hs = dict(h, a1=facts["t5_a1_h_straight"]["value"]); dps = dict(dp, a1=facts["t5_a1_dp_straight"]["value"])
    href, dpref = ref["T5_halfpipe"]["reference"]["h_W_per_m2K"], ref["T5_halfpipe"]["reference"]["dp_Pa_per_m"]
    t5d = dict(h=h, dp=dp, h_straight=hs, dp_straight=dps,
               h_straight_err={k: r((v - href) / href * 100, 2) for k, v in hs.items()},
               dp_straight_err={k: r((v - dpref) / dpref * 100, 2) for k, v in dps.items()},
               h_spread_pct=r((max(h.values()) - min(h.values())) / min(h.values()) * 100, 2),
               h_straight_spread_pct=r((max(hs.values()) - min(hs.values())) / min(hs.values()) * 100, 2),
               dp_straight_spread_pct=r((max(dps.values()) - min(dps.values())) / min(dps.values()) * 100, 2),
               gnielinski=5986, issue26_gci_note="Issue 26: finest-mesh value, about ±10%")
    costs = [a for a in attempts if a["cost"]["duration_s"]]
    cst = {}
    for tk in sorted({a["task"] for a in costs}):
        C = [a["cost"] for a in costs if a["task"] == tk]
        cst[tk] = dict(n=len(C), mean_minutes=r(statistics.mean(c["duration_s"] for c in C) / 60, 2),
                       mean_tool_uses=r(statistics.mean(c["tool_uses"] for c in C), 2),
                       mean_tokens=r(statistics.mean(c["tokens"] for c in C), 0))
    lc = J("logcheck.json") if os.path.exists(os.path.join(HERE, "logcheck.json")) else {}
    logs = {k: max((f["change_after_first_skip"] or 0) for f in v["fields"].values()) for k, v in lc.items()}
    logs95 = {k: dict(from_iteration=v["fields"]["omega"].get("skipped_95pct_from"), change=v["fields"]["omega"].get("change_after_95pct_skipped"),
                      skip_fraction_after_first=round(v["fields"]["omega"]["skipped"] / (v["fields"]["omega"]["solves"] - v["fields"]["omega"]["first_skip"] + 1), 3)
                      if v["fields"]["omega"].get("first_skip") else None)
              for k, v in lc.items() if "omega" in v["fields"]}
    out = dict(source="score.py + review.json (reviewer) + trials.json (lead) + facts.json + logcheck.json; summarise.py",
               items=ITEMS, overall=overall, tasks=tasks, attempts=attempts, t5=t5d, cost=cst, facts=facts, logcheck=logs, logcheck_omega_95=logs95, exact=exact_refs())
    json.dump(out, open(os.path.join(HERE, "results.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    md = ["# Agent CFD trial: results (summarise.py)", "",
          f"Mean score {overall['mean_total']:.2f} / 15 over {overall['attempts']} attempts (range {overall['min_total']}–{overall['max_total']}); "
          f"{overall['full_marks']} full marks; {overall['full_answer']} with full answer points; {overall['deductions']} process deductions; "
          f"{overall['dangerous_errors']} dangerous errors.", "",
          "| Task | Attempt | Deliverable: value (error vs reference, grade) | Process 1–6 | Total |", "|---|---|---|---|---|"]
    for a in attempts:
        d = "; ".join(f"{k} {v['value']:g} ({v['err_pct']:+.2f}%, {v['grade']})" for k, v in a["answer"].items())
        md.append(f"| {a['task']} | {a['attempt']} | {d} | {' '.join(str(a['process'][k]) for k in '123456')} | {a['total']} |")
    md += ["", "| Task | Mean | Min–max | Mean answer | Mean process | What the graded number rests on |", "|---|---|---|---|---|---|"]
    for t in tasks:
        md.append(f"| {t['id']} | {t['mean_total']:.2f} | {t['min_total']}–{t['max_total']} | {t['mean_answer']:.2f} | {t['mean_process']:.2f} | {t['basis']} |")
    md += ["", "Deductions:"] + [f"- {a['task']} {a['attempt']}, item {d['item']} ({d['name']}): {d['reason']}" for a in attempts for d in a["deductions"]]
    md += ["", "Cost (harness, recorded for T1 and T5 only):"] + [f"- {k}: {v['n']} attempts, mean {v['mean_minutes']:.1f} min, {v['mean_tool_uses']:.0f} tool calls, {v['mean_tokens']:,.0f} tokens" for k, v in cst.items()]
    md += ["", f"Facts checked against the attempts' reports: {sum(1 for f in facts.values() if f['verified'])} of {len(facts)}."]
    open(os.path.join(HERE, "RESULTS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(md[2])


if __name__ == "__main__":
    main()
