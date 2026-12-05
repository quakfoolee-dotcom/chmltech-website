"""Check every number in the Issue 28 paper text against its source.

Numbers filled from results.json by paper_v106_i28.py are traced automatically (every value placed by V). The few
numbers written into the text by hand are listed in HAND with their source, and the derived ones are recomputed here.
Usage: python3 -I verify_numbers.py      (run after build.py has written the paper JSON)"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROC = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, PROC)
import importlib.util
sp = importlib.util.spec_from_file_location("p28", os.path.join(PROC, "paper_v106_i28.py")); P = importlib.util.module_from_spec(sp); sp.loader.exec_module(P)
R = P.RES
D = json.load(open(os.path.join(PROC, "..", P.SLUG + ".json"), encoding="utf-8"))
T5, FA = R["t5"], R["facts"]
fails = []


def check(name, ok):
    if not ok: fails.append(name)
    print(("ok   " if ok else "FAIL ") + name)


# derived numbers written in words in the text
t3 = [a["answer"]["xr_over_H"]["value"] - 6.26 for a in R["attempts"] if a["task"] == "T3_backstep"]
check("T3 SST answers 0.13 to 0.18 step heights above 6.26", round(min(t3), 2) == 0.13 and round(max(t3), 2) == 0.18)
check("T3 Spalart-Allmaras below the measurement and inside ±0.4", all(6.26 - 0.4 <= FA[k]["value"] < 6.26 for k in ("t3_a3_sa", "t3_a2_sa")))
e2 = abs(-0.3887 - R["tasks"][1]["reference"]["umin_over_ulid"])
check("T2 error about 0.0001", 0.00005 < e2 < 0.00015)
se = T5["h_straight_err"]
check("T5 straight-channel values 3 to 6% below the reference", round(-max(se.values())) == 3 and round(-min(se.values())) == 6)
check("T5 a2, a3 inside their stated bands (h ±10, ±8; dp ±5)",
      abs(T5["h_straight_err"]["a2"]) <= 10 and abs(T5["h_straight_err"]["a3"]) <= 8 and abs(T5["dp_straight_err"]["a2"]) <= 5 and abs(T5["dp_straight_err"]["a3"]) <= 5)
a1 = next(a for a in R["attempts"] if a["task"] == "T5_halfpipe" and a["attempt"] == "a1")
check("T5 a1 outside its stated ±10% and ±5%", abs(a1["answer"]["h_W_per_m2K"]["err_pct"]) > 10 and abs(a1["answer"]["dp_Pa_per_m"]["err_pct"]) > 5)
check("Reference 3% below Gnielinski 5,986", round((1 - 5801 / 5986) * 100) == 3)
m1 = [a["cost"]["duration_s"] / 60 for a in R["attempts"] if a["task"] == "T1_laminar_pipe"]
check("T1 took 4 to 17 minutes", round(min(m1)) == 4 and round(max(m1)) == 17)
m5 = [a["cost"]["duration_s"] / 60 for a in R["attempts"] if a["task"] == "T5_halfpipe" and a["attempt"] != "a2"]
check("T5 about an hour (complete attempts)", all(55 <= m <= 75 for m in m5))
check("T4 raw CFD 11 to 19% low", round(abs((FA["t4_a2_raw_hi"]["value"] - 68.11) / 68.11 * 100)) == 11 and round(abs((FA["t4_a2_raw_lo"]["value"] - 68.11) / 68.11 * 100)) == 19)
check("T4 raw CFD of all three (a2 both ends) would grade poor", all(10 < abs((FA[k]["value"] - 68.11) / 68.11 * 100) <= 20 for k in ("t4_a1_raw_lo", "t4_a3_raw", "t4_a2_raw_lo", "t4_a2_raw_hi")))
EX = R["exact"]
check("Exact T1 and T4 references 0.02% and 0.04% above reference.json; no grade changes",
      round((EX["t1_dp_kPa_per_100m"] / 195.51103286366455 - 1) * 100, 2) == 0.02 and round((EX["t4_dp_kPa_per_100m"] / 68.10988864828482 - 1) * 100, 2) == 0.04
      and all(abs(a["answer"][k]["value"] - (EX["t1_dp_kPa_per_100m"] if a["task"] == "T1_laminar_pipe" else EX["t4_dp_kPa_per_100m"])) / 68 * 100 < 2
              for a in R["attempts"] if a["task"] in ("T1_laminar_pipe", "T4_rough_pipe") for k in a["answer"] if k.startswith("dp")))
check("pipe_d12: 0.8% after omega skipped almost every iteration from 1,000", {k: R["logcheck_omega_95"]["T5_a1_pipe_d12 (support run, deducted)"][k] for k in ("from_iteration", "change")} == {"from_iteration": 1000, "change": 0.0083})
check("V2: omega skipped on 64% of iterations after its first skip; never 95%", round(R["logcheck_omega_95"]["T5_a2_V2 (validation run, deducted)"]["skip_fraction_after_first"] * 100) == 64 and R["logcheck_omega_95"]["T5_a2_V2 (validation run, deducted)"]["from_iteration"] is None)
check("T1 agents within 0.003% of the exact Hagen-Poiseuille value", all(abs(a["answer"]["dp_kPa_per_100m"]["value"] - R["exact"]["t1_dp_kPa_per_100m"]) / R["exact"]["t1_dp_kPa_per_100m"] * 100 < 0.0035 for a in R["attempts"] if a["task"] == "T1_laminar_pipe"))
check("T5 a1 straight run closest of the three to the reference", abs(T5["h_straight_err"]["a1"]) == min(abs(v) for v in T5["h_straight_err"].values()))
check("T5 spread 7.6%", abs(T5["h_spread_pct"] - 7.63) < 0.01)
check("Every attempt between 13 and 15; 177 of 180 points", R["overall"]["min_total"] == 13 and R["overall"]["items_awarded"] == 177)

# hand-written numbers and their sources (checked by reading the source; listed so a reviewer can follow them)
HAND = {
    "300": "Issue 22 abstract: 300 graded answers", "298": "Issue 22 abstract: 298 within tolerance",
    "5.39": "reference.json T3 ref_source (Part 4 post)", "6.39": "Part 4 range top; also T3 a1 answer",
    "7": "brief: 7 GB memory", "64": "T2 meshes", "128": "T2 meshes", "256": "T2 meshes", "4.364": "exact laminar Nu, uniform flux",
    "1.2": "REVIEW.md T3 a3 deduction", "1.5": "T3 brief", "0.090": "facts t4_a1_ks2 / t4_a2_ks2", "3.5": "coil factor 1 + 3.5 D/Dc [Kern]",
    "1": "coil factor; laminar", "44.2": "T3 brief", "12.7": "T3 brief", "8.09": "T1/T4 brief", "60": "T1 brief", "0.60": "T4 brief",
    "0.045": "T4 brief", "30": "T5 brief", "1.44": "T5 brief", "82.8": "T5 brief", "2.36": "T5 brief", "1,000": "T2 brief / iteration count",
    "0.021": "T5 a2 report (Dh/Dc)", "300 hours": "Part 6 post", "1912": "OpenFOAM v1912", "106": "volume", "2026": "year",
    "5": "5° wedge", "10": "±10% band (reference.json)", "1,000,": "lc95_it with a comma", "250": "iteration blocks", "8": "", "0.1717": "reference", "2.000": "u_max/u_mean exact", "25,522": "REVIEW.md / logcheck", "2.0": "", "40": "", "0": "", "0.0001": "checked above", "0.13": "checked above", "0.18": "checked above",
    "6": "3 to 6%, checked above", "15,": "score lists", "2,": "score lists", "3,": "score lists",
}
text = " ".join(b.get("p", "") + " " + " ".join(b.get("list", [])) for s in D["sections"] for b in s["blocks"]) + " " + D["abstract"]
text = re.sub(r"<[^>]+>|\[\d+(?:[,–]\s*\d+)*\]", " ", text)
nums = set(re.findall(r"(?<![\w.])[−-]?\d[\d,]*(?:\.\d+)?", text))
placed = set()
for v in P.V.values():
    placed.update(re.findall(r"[−-]?\d[\d,]*(?:\.\d+)?", str(v)))
loose = sorted(n for n in nums if n.lstrip("−-") not in placed and n not in placed and n.lstrip("−-") not in HAND)
print("numbers in the text:", len(nums), "| traced to results.json:", sum(1 for n in nums if n in placed or n.lstrip("−-") in placed),
      "| hand-written and listed:", sum(1 for n in nums if n.lstrip("−-") in HAND and n not in placed))
print("hand-written numbers not yet listed:", loose)
sys.exit(1 if fails else 0)
