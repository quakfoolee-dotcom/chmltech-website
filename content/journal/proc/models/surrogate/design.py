"""Design of the surrogate dataset (Chmltech Online Journal, Vol. 106, Issue 25) -> design.json.

Inputs (four-blade pitched blade turbine in reactor R-101, blade width D/5, 84 rpm):
  angle  blade angle from the horizontal, 30-60 deg
  d_t    impeller diameter / tank diameter, 0.25-0.50
  c_t    clearance (blade mid-height) / tank diameter, 0.20-0.50
Sets:
  anchor   the Issue 24 pitched blade turbine (45 deg, D/T = 0.377, C/T = 1/3), coarse mesh: reproduces Issue 24
  train    32 points of a scrambled Sobol sequence (seed 25), in sequence order; the first 8, 16, 24 and 32 points are
           each space-filling as designed, but cases that did not settle are dropped from every fit, which leaves gaps
           (used, settled cases only, for the learning curve and as the non-adaptive baseline for active learning)
  test     8 points of a separate Latin hypercube (seed 2025), inside the central 90% of each range
  extrap   4 deliberate extrapolations, one input outside its range at a time, the others at the Issue 24 values:
           70 deg, a 90 deg flat-blade turbine (radial), D/T = 0.55, C/T = 0.15
  active   added later by active.py (up to 8 points chosen by the Gaussian process's largest uncertainty)
"""
import json, os
import numpy as np
from scipy.stats import qmc

HERE = os.path.dirname(os.path.abspath(__file__))
LO = np.array([30.0, 0.25, 0.20]); HI = np.array([60.0, 0.50, 0.50])
NAMES = ("angle", "d_t", "c_t")
BASE = dict(angle=45.0, d_t=0.88 / 2.335088649881472, c_t=1.0 / 3.0)   # Issue 24 (D = 0.88 m, T = 2.335 m, C = T/3)


PREFIX = dict(train="s", test="h", extrap="x", active="l", check="v")   # Sobol, held-out, extrapolation, learned (active)


def pt(i, x, s): return dict(id=f"pbt_{PREFIX[s]}{i:02d}", set=s, angle=round(float(x[0]), 3), d_t=round(float(x[1]), 4), c_t=round(float(x[2]), 4))


def build():
    cases = [dict(id="pbt_a00", set="anchor", **BASE)]
    sob = qmc.Sobol(d=3, scramble=True, seed=25).random(32)
    cases += [pt(i + 1, LO + u * (HI - LO), "train") for i, u in enumerate(sob)]
    lhs = qmc.LatinHypercube(d=3, seed=2025).random(8)
    lo, hi = LO + 0.05 * (HI - LO), HI - 0.05 * (HI - LO)
    cases += [pt(i + 1, lo + u * (hi - lo), "test") for i, u in enumerate(lhs)]
    ex = [(70.0, BASE["d_t"], BASE["c_t"]), (90.0, BASE["d_t"], BASE["c_t"]), (45.0, 0.55, BASE["c_t"]), (45.0, BASE["d_t"], 0.15)]
    cases += [pt(i + 1, np.array(x), "extrap") for i, x in enumerate(ex)]
    return dict(inputs=dict(zip(NAMES, zip(LO.tolist(), HI.tolist()))), base=BASE, cases=cases)


if __name__ == "__main__":
    f = os.path.join(HERE, "design.json")
    old = json.load(open(f)) if os.path.exists(f) else None
    d = build()
    if old:   # keep any active-learning points already added
        d["cases"] += [c for c in old["cases"] if c["set"] in ("active", "check")]
    json.dump(d, open(f, "w"), indent=1)
    print(len(d["cases"]), "cases")
    for c in d["cases"]: print(c)
