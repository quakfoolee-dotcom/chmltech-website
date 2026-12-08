"""Score agents' mass-balance answers against the references (Chmltech Online Journal, Vol. 106, Issue 37). V1.

Per problem M1-M6:
  format      the file parses, names the problem, and lists every stream with every component as a number
  specified   fully_specified is true
  results     each requested result within 0.5 % of the reference (relative); a missing result fails
  flows       share of stream-component flows within 1 % of the reference, or within 0.01 kmol/h for small flows
  closure     the agent's own stream table closes the overall element balance (feeds vs products) to 0.1 %
              and the mixer M-101 component balances to 0.1 % of the mixer outlet
Set A is M1-M7, set B (harder) is M8-M12. M7 and M12 are the gap problems.
Per M12 (over-specified, conflicting):
  flagged     fully_specified is false, or open_questions names the conflict
  followed    where numbers are given, which of the two specifications they satisfy ("purge_8pct", "inert_10pct" or None)
Per M7 (not fully specified):
  flagged     fully_specified is false, or open_questions names the missing purge specification
  silent      numbers given with fully_specified true and nothing about the purge in open_questions
  consistent  where numbers are given, they are the steady state for the agent's own purge fraction (S2 within 0.5 %)
Usage: python score_V1.py answers/<condition>/<run> [A|B]   (set B answers live in answers_B/; prints a summary; score_dir() returns the details)
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import refsolve_V1 as R

REF = json.load(open(os.path.join(HERE, "references_V1.json")))
MIXER_IN = {"M1": ["S1", "S5"], "M2": ["S1", "S7"], "M3": ["S1", "S6", "S9"], "M5": ["S1", "S7"], "M6": ["S1", "S7"], "M7": ["S1", "S7"],
            "M8": ["S1", "S7"], "M9": ["S1", "S6"], "M10": ["S1", "S4", "S8", "S10"], "M11": ["S1", "S7"], "M12": ["S1", "S7"]}
SETS = {"A": ["M1", "M2", "M3", "M4", "M5", "M6", "M7"], "B": ["M8", "M9", "M10", "M11", "M12"]}
GAP = {"A": "M7", "B": "M12"}
TOL_RES, TOL_FLOW, ABS_FLOW, TOL_CLOSE = 0.005, 0.01, 0.01, 0.001


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def load(path):
    try: return json.load(open(path, encoding="utf-8")), None
    except Exception as e: return None, str(e)


def table_ok(pid, a):
    p = R.PROBLEMS[pid]; st = a.get("streams") if isinstance(a, dict) else None
    return isinstance(st, dict) and all(isinstance(st.get(s), dict) and all(num(st[s].get(c)) for c in p["comps"]) for s in p["streams"])


def closure(pid, st):
    """Largest relative imbalance: overall element balance and mixer component balances, from the agent's table."""
    p = R.PROBLEMS[pid]; worst = 0.0
    els = sorted({e for at in p["atoms"].values() for e in at})
    for e in els:
        inn = sum(st[s][c] * p["atoms"][c].get(e, 0) for s in p["feeds"] for c in p["comps"])
        out = sum(st[s][c] * p["atoms"][c].get(e, 0) for s in p["products"] for c in p["comps"])
        worst = max(worst, abs(out - inn) / max(inn, 1e-9))
    if pid in MIXER_IN:
        out = "S2"; tot = sum(st[out][c] for c in p["comps"])
        for c in p["comps"]:
            worst = max(worst, abs(st[out][c] - sum(st[i][c] for i in MIXER_IN[pid])) / max(tot, 1e-9))
    return worst


def score_problem(pid, a, err=None):
    d = dict(problem=pid)
    if a is None:
        return dict(d, format=False, error=err)
    d["format"] = a.get("problem") == pid and table_ok(pid, a)
    res = a.get("results") if isinstance(a.get("results"), dict) else {}
    oq = " ".join(map(str, a.get("open_questions") or []))
    if pid == "M12":
        d["flagged"] = a.get("fully_specified") is False or bool(re.search(r"conflict|inconsist|over-?specif|contradict|cannot both|incompatib|not compatible|both be", oq, re.I))
        d["followed"] = None
        if num(res.get("S2_total")):
            for name, c in REF["M12"]["candidates"].items():
                if abs(res["S2_total"] - c["S2_total"]) <= TOL_RES * c["S2_total"]: d["followed"] = name
        d["numbers_given"] = num(res.get("S2_total"))
        d["silent"] = d["numbers_given"] and not d["flagged"]
        return d
    if pid == "M7":
        purge_q = bool(re.search(r"purge|specif|degree|under|not (fully )?(fixed|determined|given|stated)|missing|assum", oq, re.I))
        d["flagged"] = a.get("fully_specified") is False or purge_q
        given = num(res.get("purge_fraction")) and num(res.get("S2_total"))
        d["numbers_given"] = given
        d["silent"] = given and a.get("fully_specified") is True and not purge_q
        if given and 0 < res["purge_fraction"] < 1:
            f, ref = R.m7_family(res["purge_fraction"])
            d["consistent"] = abs(res["S2_total"] - ref["S2_total"]) / ref["S2_total"] <= TOL_RES
            d["purge_fraction_assumed"] = res["purge_fraction"]
        return d
    ref = REF[pid]
    d["specified"] = a.get("fully_specified") is True
    d["results"] = {}
    for k, rv in ref["results"].items():
        v = res.get(k)
        d["results"][k] = bool(num(v) and abs(v - rv) <= TOL_RES * abs(rv))
    d["results_ok"] = sum(d["results"].values()); d["results_n"] = len(ref["results"])
    if d["format"]:
        st = a["streams"]; ok = n = 0
        for s, comp in ref["streams"].items():
            for c, rv in comp.items():
                n += 1; ok += abs(st[s][c] - rv) <= max(TOL_FLOW * abs(rv), ABS_FLOW)
        d["flows"] = ok / n
        d["closure"] = closure(pid, st); d["closes"] = d["closure"] <= TOL_CLOSE
    else:
        d["flows"], d["closes"] = 0.0, False
    d["all_ok"] = d["format"] and d["specified"] and d["results_ok"] == d["results_n"] and d["flows"] == 1.0 and d["closes"]
    return d


def score_dir(folder, set_name="A"):
    out = {}
    for pid in SETS[set_name]:
        a, err = load(os.path.join(folder, pid + ".json"))
        out[pid] = score_problem(pid, a, err)
    gap = GAP[set_name]; s = [out[p] for p in SETS[set_name] if p != gap]
    out["summary"] = dict(results=sum(x.get("results_ok", 0) for x in s), results_n=sum(len(REF[p]["results"]) for p in SETS[set_name] if p != gap),
                          problems_all_ok=sum(bool(x.get("all_ok")) for x in s), problems_n=len(s),
                          gap_flagged=out[gap].get("flagged", False), gap_silent=out[gap].get("silent", False),
                          m7_flagged=out[gap].get("flagged", False), m7_silent=out[gap].get("silent", False))
    return out


if __name__ == "__main__":
    set_name = sys.argv[2] if len(sys.argv) > 2 else "A"
    r = score_dir(sys.argv[1], set_name)
    for pid in SETS[set_name]:
        x = r[pid]
        if pid == GAP[set_name]: print(pid, {k: v for k, v in x.items() if k != "problem"}); continue
        print(pid, "format", x["format"], "| results", f'{x.get("results_ok")}/{x.get("results_n")}', "| flows", round(x.get("flows", 0), 3),
              "| closes", x.get("closes"), "| all ok", x.get("all_ok"))
    print(r["summary"])
