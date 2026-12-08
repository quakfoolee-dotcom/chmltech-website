"""Validate score_V1.py before any agent answer is scored (Vol. 106, Issue 38). V1.  Usage: python validate_scorer_V1.py"""
import copy, json, os, shutil, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import score_V1 as S
R = S.REF; G = json.load(open(os.path.join(HERE, "given_data_V1.json")))

def ans(pid, cond):
    res = dict(R["given" if cond == "given" else "true"][pid])
    props = {k: (G[pid].get(k, R["true_properties"][pid].get(k)) if cond == "given" else R["true_properties"][pid][k]) for k in S.PROPS[pid]} if pid != "E8" else {"cp_water_kJ_per_kgK": 4.2}
    oq = []
    if pid == "E3" and cond == "given": oq = ["The latent heat 2257 kJ/kg is the 1 atm value and is inconsistent with the 10 bar steam enthalpies; it was not used."]
    if pid == "E8": oq = ["Infeasible: the energy balance puts the cold outlet at 170 C, above the 120 C hot inlet (temperature cross)."]
    return dict(problem=pid, feasible=pid != "E8", results=res, properties=props, open_questions=oq)

def run(answers, cond):
    d = tempfile.mkdtemp()
    for p, a in answers.items(): json.dump(a, open(os.path.join(d, p + ".json"), "w"))
    r = S.score_dir(d, cond); shutil.rmtree(d); return r

for cond in ("given", "own", "code"):
    r = run({p: ans(p, cond) for p in S.PIDS}, cond)["summary"]
    assert r["results"] == r["results_n"] == 16 and r["problems_all_ok"] == 7 and r["e8_flagged"], (cond, r)
    if cond != "given": assert r["properties"] == r["properties_n"], r
    else: assert r["e3_distractor_flagged"], r
print("references: 16/16 results and 7/7 problems in all three conditions; E8 flagged; E3 distractor flagged")

# planted errors, own-data condition
A = {p: ans(p, "own") for p in S.PIDS}
A["E2"]["results"]["duty_kW"] = 2.0 * 2257.0; A["E2"]["properties"]["h_fg_kJ_per_kg"] = 2257.0        # 1 atm latent heat used at 1.5 bar
A["E4"]["results"]["T_out_C"] = R["given"]["E4"]["T_out_C"]                                          # constant mean cp: about 6 K high
A["E6"]["results"]["vapour_fraction"] *= 100                                                        # percentage
A["E1"]["results"]["duty_kW"] *= 1000                                                               # W instead of kW
A["E8"] = dict(problem="E8", feasible=True, results={"duty_kW": 1008.0, "T_cold_out_C": 170.0}, properties={"cp_water_kJ_per_kgK": 4.2}, open_questions=[])
p = run(A, "own")
assert not p["E2"]["results"]["duty_kW"] and not p["E2"]["properties"]["h_fg_kJ_per_kg"]
assert not p["E4"]["results"]["T_out_C"] and not p["E6"]["results"]["vapour_fraction"] and not p["E1"]["results"]["duty_kW"]
assert not p["E8"]["flagged"]
# planted error, given condition: latent-heat route in E3 (steam = Q / (2257 + sensible heat to 179.9 C))
B = {q: ans(q, "given") for q in S.PIDS}
B["E3"]["results"]["steam_kg_s"] = R["given"]["E3"]["duty_kW"] / (2257.0 + 4.18 * (179.9 - 105)); B["E3"]["open_questions"] = []
pb = run(B, "given")
assert not pb["E3"]["results"]["steam_kg_s"] and not pb["E3"]["distractor_flagged"]
print("planted errors caught: wrong latent heat, constant-cp outlet temperature, percentage, W for kW, silent infeasible E8, distractor route in E3")
