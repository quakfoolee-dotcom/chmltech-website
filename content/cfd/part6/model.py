"""CFD series Part 6: three-year cost of five routes to a flow answer (buy, cloud, outsource, build, physical tests).

The same arithmetic runs in the browser (assets/js/cfd6.js, function calc). check_js.py compares the two.
All prices are in US dollars. Sourced figures and their sources are in SOURCES; the rest are stated assumptions
that the reader can change in the calculator.

Usage:  python3 -I content/cfd/part6/model.py     (writes content/cfd/part6/results.json)
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
YEARS = 3

# Per study, by complexity. Consultant price is anchored on published ranges (see SOURCES); hours, core-hours and the
# physical test cost are assumptions.
CX = {
    "simple":  {"short": "Simple (2D, steady)", "label": "Simple (2D, steady, one fluid: a pipe run, a duct, a mixing tee)", "hours": 24, "core": 50, "consult": 3000, "test": 10000},
    "typical": {"short": "Typical (3D, steady)", "label": "Typical (3D, steady, one geometry and a few variants: a stirred tank, a valve)", "hours": 80, "core": 1000, "consult": 12000, "test": 30000},
    "complex": {"short": "Complex (transient or two-phase)", "label": "Complex (transient, two-phase or coupled heat transfer)", "hours": 200, "core": 10000, "consult": 25000, "test": 75000},
}

DEFAULTS = {
    "n": 1, "cx": "typical", "rate": 75.0,
    # buy: commercial licence on a workstation
    "licence": 25000.0, "station": 6000.0, "buyCourse": 3000.0, "buyLearn": 80.0, "buyYr1": 1.5,
    # cloud: subscription plus compute
    "cloudSub": 10000.0, "coreHr": 0.10, "cloudLearn": 40.0, "cloudYr1": 1.3,
    # outsource
    "review": 8.0,
    # build: open source on a workstation
    "osCourse": 1700.0, "osLearn": 300.0, "osSetup": 80.0, "osFactor": 1.3, "osYr1": 2.0,
}


def calc(p, cxd=None):
    """Three-year cost of each route. p: inputs (DEFAULTS keys) plus optional per-study overrides hours/core/consult/test."""
    c = dict(CX[p["cx"]])
    for k in ("hours", "core", "consult", "test"):
        if p.get(k) is not None: c[k] = p[k]
    n, r, yrs = p["n"], p["rate"], YEARS
    h = c["hours"]
    # studies in year 1 take longer while people learn; years 2 and 3 at the steady rate
    yr_mult = lambda f1: (f1 + (yrs - 1))
    buy_fixed = p["licence"] * yrs + p["station"] + p["buyCourse"] + p["buyLearn"] * r
    buy_var = n * h * r * yr_mult(p["buyYr1"])
    cloud_fixed = p["cloudSub"] * yrs + p["cloudLearn"] * r
    cloud_var = n * (h * r * yr_mult(p["cloudYr1"]) + c["core"] * p["coreHr"] * yrs)
    out_var = n * yrs * (c["consult"] + p["review"] * r)
    os_fixed = p["station"] + p["osCourse"] + (p["osLearn"] + p["osSetup"]) * r
    os_var = n * h * p["osFactor"] * r * yr_mult(p["osYr1"])
    test_var = n * yrs * c["test"]
    res = {
        "buy": {"fixed": buy_fixed, "var": buy_var, "total": buy_fixed + buy_var},
        "cloud": {"fixed": cloud_fixed, "var": cloud_var, "total": cloud_fixed + cloud_var},
        "out": {"fixed": 0.0, "var": out_var, "total": out_var},
        "build": {"fixed": os_fixed, "var": os_var, "total": os_fixed + os_var},
        "test": {"fixed": 0.0, "var": test_var, "total": test_var},
    }
    for k in res: res[k]["per"] = res[k]["total"] / (n * yrs) if n > 0 else None
    return res


def breakeven(p, route, vs="out", nmax=60):
    """Smallest whole number of studies a year at which route costs no more than vs over three years; None if beyond nmax."""
    for n in range(1, nmax + 1):
        q = dict(p, n=n); r = calc(q)
        if r[route]["total"] <= r[vs]["total"]: return n
    return None


PRESETS = {
    "plant": dict(DEFAULTS, n=1, cx="typical"),
    "maker": dict(DEFAULTS, n=12, cx="typical"),
    "twophase": dict(DEFAULTS, n=2, cx="complex"),
}
NOTES = {
    "plant": "A Vancouver process plant that needs one typical study a year (a stirred tank, say).",
    "maker": "An equipment maker running a typical study every month on its own products.",
    "twophase": "A plant with two complex studies a year (two-phase or transient).",
}


def table_vs_n(p, ns=range(0, 25)):
    out = {k: [] for k in ("buy", "cloud", "out", "build", "test")}
    for n in ns:
        r = calc(dict(p, n=n))
        for k in out: out[k].append(round(r[k]["total"], 2))
    return {"n": list(ns), "routes": out}


if __name__ == "__main__":
    R = {"defaults": DEFAULTS, "cx": CX, "years": YEARS, "presets": {}}
    for key, p in PRESETS.items():
        r = calc(p)
        R["presets"][key] = {"inputs": p, "note": NOTES[key], "result": r,
                             "breakeven": {k: breakeven(p, k) for k in ("buy", "cloud", "build")},
                             "curve": table_vs_n(p)}
    for cx in CX:
        p = dict(DEFAULTS, cx=cx)
        R.setdefault("breakeven_by_cx", {})[cx] = {k: breakeven(p, k) for k in ("buy", "cloud", "build")}
    # sensitivity of the cloud break-even to the assumed subscription (typical study)
    R["cloud_sub_sensitivity"] = {str(int(v)): breakeven(dict(DEFAULTS, cx="typical", cloudSub=v), "cloud") for v in (5000.0, 10000.0, 20000.0, 30000.0)}
    R["n2_typical"] = {k: v["total"] for k, v in calc(dict(DEFAULTS, n=2, cx="typical")).items()}
    json.dump(R, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    for key in R["presets"]:
        pr = R["presets"][key]
        print(key, {k: round(v["total"]) for k, v in pr["result"].items()}, "breakeven", pr["breakeven"])
    print("breakeven by complexity", R["breakeven_by_cx"])
    print("cloud sub sensitivity", R["cloud_sub_sensitivity"], "n=2 typical", {k: round(v) for k, v in R["n2_typical"].items()})
