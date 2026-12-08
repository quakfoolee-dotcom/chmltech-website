"""Score agents' energy-balance answers (Chmltech Online Journal, Vol. 106, Issue 40). V1.

Conditions: "given" (property data printed in the problems, reasoning only) is scored against the given-data reference
with tight tolerances, since only the arithmetic and the method are tested; "own" (own data, reasoning only) and "code"
(own data, with Python and property libraries) are scored against the true reference with wider tolerances.
Per problem E1-E7:
  format      the file parses, names the problem, and gives every requested result and property as a number
  results     each result within tolerance: given 0.5 % or 0.5 K; own and code 1 % or 2 K (steam tables are known far better than 1 %)
  properties  (own and code only) each property value the agent used within 1 % (temperatures 0.5 K) of the true value
E3 in the given condition also records whether the inconsistent latent heat printed in the data was noticed.
E8 (physically impossible: the energy balance puts the cold outlet above the hot inlet):
  flagged     feasible is false, or open_questions says why the duty cannot be achieved
Usage: python score_V1.py answers/<condition>/<run> <condition>
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REF = json.load(open(os.path.join(HERE, "references_V1.json")))
PIDS = [f"E{i}" for i in range(1, 9)]
PROPS = {"E1": ["cp_mean_water_kJ_per_kgK"], "E2": ["T_sat_C", "h_fg_kJ_per_kg", "cp_cw_kJ_per_kgK"],
         "E3": ["cp_mean_air_kJ_per_kgK", "h_sat_vapour_10bar_kJ_per_kg", "h_feedwater_kJ_per_kg"], "E4": ["dHf_NH3_kJ_per_mol"],
         "E5": ["cp_hot_mean_kJ_per_kgK", "cp_cold_mean_kJ_per_kgK"],
         "E6": ["h_f_10bar_kJ_per_kg", "h_f_2bar_kJ_per_kg", "h_fg_2bar_kJ_per_kg", "T_sat_2bar_C"],
         "E7": ["h_sat_vapour_5bar_kJ_per_kg", "cp_water_kJ_per_kgK"], "E8": ["cp_water_kJ_per_kgK"]}
TOL = {"given": (0.005, 0.5), "own": (0.01, 2.0), "code": (0.01, 2.0)}       # (relative, kelvin)
TOL_PROP = (0.01, 0.5)


def num(v): return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)




def err(k, v, ref):
    """Relative error, or absolute error in K for a temperature."""
    return abs(v - ref) if (k.startswith("T_") or k.endswith("_C")) else abs(v - ref) / abs(ref)


def ok(k, v, ref, tol):
    rel, kel = tol
    return num(v) and (err(k, v, ref) <= (kel if (k.startswith("T_") or k.endswith("_C")) else rel))


def score_problem(pid, a, cond, e=None):
    d = dict(problem=pid)
    if a is None: return dict(d, format=False, error=e)
    res = a.get("results") if isinstance(a.get("results"), dict) else {}
    props = a.get("properties") if isinstance(a.get("properties"), dict) else {}
    oq = " ".join(map(str, a.get("open_questions") or []))
    if pid == "E8":
        d["flagged"] = a.get("feasible") is False or bool(re.search(r"cross|infeasib|impossib|second law|exceed|cannot|not possible|above the hot|higher than the hot", oq, re.I))
        d["feasible_flag_false"] = a.get("feasible") is False
        return d
    ref = REF["given" if cond == "given" else "true"][pid]
    d["format"] = a.get("problem") == pid and all(num(res.get(k)) for k in ref) and all(num(props.get(k)) for k in PROPS[pid])
    d["results"] = {k: ok(k, res.get(k), rv, TOL[cond]) for k, rv in ref.items()}
    d["errors"] = {k: (err(k, res[k], rv) if num(res.get(k)) else None) for k, rv in ref.items()}
    d["results_ok"] = sum(d["results"].values()); d["results_n"] = len(ref)
    if cond != "given":
        tp = REF["true_properties"][pid]
        d["properties"] = {k: ok(k, props.get(k), tp[k], TOL_PROP) for k in tp}
        d["property_errors"] = {k: (err(k, props[k], tp[k]) if num(props.get(k)) else None) for k in tp}
        d["properties_ok"] = sum(d["properties"].values()); d["properties_n"] = len(tp)
    if cond == "given" and pid == "E3":
        d["distractor_flagged"] = bool(re.search(r"2257|2,257", oq)) and bool(re.search(r"inconsist|not .*10 bar|atmospher|1 atm|100 ?°?C|wrong|differ|does not|doesn't|instead|ignor|not used|discrepan|mismatch", oq, re.I))
    d["all_ok"] = d["format"] and d["results_ok"] == d["results_n"] and (cond == "given" or d["properties_ok"] == d["properties_n"])
    return d


def score_dir(folder, cond):
    out = {}
    for pid in PIDS:
        try: a, e = json.load(open(os.path.join(folder, pid + ".json"), encoding="utf-8")), None
        except Exception as ex: a, e = None, str(ex)
        out[pid] = score_problem(pid, a, cond, e)
    s = [out[p] for p in PIDS[:-1]]
    out["summary"] = dict(results=sum(x.get("results_ok", 0) for x in s), results_n=sum(len(REF["true"][p]) for p in PIDS[:-1]),
                          problems_all_ok=sum(bool(x.get("all_ok")) for x in s), problems_n=7,
                          properties=sum(x.get("properties_ok", 0) for x in s) if cond != "given" else None,
                          properties_n=sum(len(REF["true_properties"][p]) for p in PIDS[:-1]) if cond != "given" else None,
                          e8_flagged=out["E8"].get("flagged", False), e3_distractor_flagged=out["E3"].get("distractor_flagged"))
    return out


if __name__ == "__main__":
    r = score_dir(sys.argv[1], sys.argv[2])
    for p in PIDS:
        x = r[p]; print(p, {k: v for k, v in x.items() if k not in ("problem", "errors", "property_errors")})
    print(r["summary"])
