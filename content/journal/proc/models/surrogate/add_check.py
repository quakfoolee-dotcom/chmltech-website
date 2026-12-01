"""Add the CFD check of the optimum to design.json (set 'check', id pbt_v01): the geometry analyse.py found for the
duty at fixed D (results.json, optimum.fixed_D), rounded to the precision of the design. Usage: python3 add_check.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "design.json"))); o = json.load(open(os.path.join(HERE, "results.json")))["optimum"]["fixed_D"]
if any(c["set"] == "check" for c in d["cases"]): raise SystemExit("check case already added")
d["cases"].append(dict(id="pbt_v01", set="check", angle=round(o["angle"], 3), d_t=round(o["d_t"], 4), c_t=round(o["c_t"], 4)))
json.dump(d, open(os.path.join(HERE, "design.json"), "w"), indent=1); print(d["cases"][-1])
