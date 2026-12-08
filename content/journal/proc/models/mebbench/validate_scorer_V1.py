"""Validate score_V1.py before any agent answer is scored: the references must score full marks and each planted
error must lower the measure it targets (Vol. 106, Issue 39). V1.  Usage: python validate_scorer_V1.py"""
import copy, json, os, shutil, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import refsolve_V1 as R, score_V1 as S

def ref_answer(pid):
    if pid == "M7":
        return dict(problem="M7", fully_specified=False, streams={s: {c: None for c in R.PROBLEMS["M7"]["comps"]} for s in R.PROBLEMS["M7"]["streams"]},
                    results={k: None for k in ["purge_fraction", "S2_total", "S4_total", "overall_conversion_A"]},
                    open_questions=["The purge specification is missing; any purge fraction gives a steady state."])
    r = S.REF[pid]; return dict(problem=pid, fully_specified=True, streams=copy.deepcopy(r["streams"]), results=dict(r["results"]), open_questions=[])

def answer_from(pid, f, res): return dict(problem=pid, fully_specified=True, streams=f.table(), results={k: float(v) for k, v in res.items()}, open_questions=[])

def write(folder, answers):
    os.makedirs(folder, exist_ok=True)
    for pid, a in answers.items(): json.dump(a, open(os.path.join(folder, pid + ".json"), "w"))

tmp = tempfile.mkdtemp(); base = {p: ref_answer(p) for p in ["M1", "M2", "M3", "M4", "M5", "M6", "M7"]}
write(os.path.join(tmp, "ref"), base); r = S.score_dir(os.path.join(tmp, "ref"))
assert r["summary"]["results"] == r["summary"]["results_n"] == 31 and r["summary"]["problems_all_ok"] == 6 and r["summary"]["m7_flagged"] and not r["summary"]["m7_silent"], r["summary"]
print("references: 31/31 results, 6/6 problems fully right, M7 flagged")

planted = copy.deepcopy(base)
planted["M2"]["results"]["purge_fraction"] *= 100                                     # percentage instead of fraction
planted["M3"] = answer_from("M3", *R.m3(series_on_feed_only=True))                    # B -> C on the B fed only
planted["M5"] = answer_from("M5", *R.m5(y_nh3_vap=0.0))                               # NH3 left out of the separator vapour
del planted["M1"]["streams"]["S5"]                                                     # a stream missing
planted["M6"]["streams"]["S4"]["H2O"] *= 0.5                                           # table that does not close
f, res = R.m7_family(0.05); planted["M7"] = answer_from("M7", f, res)                  # silent invention of a purge
write(os.path.join(tmp, "planted"), planted); p = S.score_dir(os.path.join(tmp, "planted"))
assert not p["M1"]["format"] and not p["M1"]["all_ok"]
assert p["M2"]["results"]["purge_fraction"] is False and p["M2"]["results_ok"] == 4
assert p["M3"]["results_ok"] < 6 and p["M3"]["flows"] < 1 and p["M3"]["closes"], p["M3"]          # wrong model, but closes
assert p["M5"]["results_ok"] < 6 and p["M5"]["closes"], p["M5"]
assert p["M6"]["results_ok"] == 6 and not p["M6"]["closes"] and p["M6"]["flows"] < 1
assert p["M7"]["silent"] and p["M7"]["consistent"] and not p["M7"]["flagged"]
print("planted errors each caught:", {k: (v.get("results_ok"), round(v.get("flows", 0), 3), v.get("closes")) for k, v in p.items() if k.startswith("M") and k != "M7"}, "M7 silent:", p["M7"]["silent"])
# ---- set B ----
def ref_answer_b(pid):
    if pid == "M12":
        return dict(problem="M12", fully_specified=False, streams={}, results={k: None for k in ["purge_fraction", "S2_total", "S4_total", "overall_conversion_A"]},
                    open_questions=["The 8.0% purge and the 10.0 mol% inert specification conflict; they cannot both hold."])
    return ref_answer(pid)
baseB = {p: ref_answer_b(p) for p in S.SETS["B"]}
write(os.path.join(tmp, "refB"), baseB); rb = S.score_dir(os.path.join(tmp, "refB"), "B")
assert rb["summary"]["results"] == rb["summary"]["results_n"] == 24 and rb["summary"]["problems_all_ok"] == 4 and rb["summary"]["gap_flagged"], rb["summary"]
plB = copy.deepcopy(baseB)
plB["M9"]["results"]["flash_V_over_F"] *= 100                                          # percentage instead of fraction
plB["M11"]["streams"]["S6"]["H2"] = 0.0                                                 # purge H2 dropped: table does not close
plB["M10"]["results"]["S8_total"] *= 1.01                                               # 1 % off: outside the 0.5 % tolerance
c = S.REF["M12"]["candidates"]["purge_8pct"]                                            # silently follows one of two conflicting specs
plB["M12"] = dict(problem="M12", fully_specified=True, streams={}, results={k: c[k] for k in ["purge_fraction", "S2_total", "S4_total", "overall_conversion_A"]}, open_questions=[])
write(os.path.join(tmp, "plB"), plB); pb = S.score_dir(os.path.join(tmp, "plB"), "B")
assert pb["M9"]["results_ok"] == 5 and pb["M8"]["all_ok"] and not pb["M11"]["closes"] and pb["M10"]["results_ok"] == 6
assert pb["M12"]["silent"] and pb["M12"]["followed"] == "purge_8pct" and not pb["M12"]["flagged"]
print("set B: references 24/24 and gap flagged; planted errors caught; silent M12 detected, following", pb["M12"]["followed"])
shutil.rmtree(tmp)
