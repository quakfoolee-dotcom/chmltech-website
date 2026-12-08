"""Smallest detectable single-field slip in the product ammonia flow (Chmltech Online Journal, Vol. 106, Issue 35). V1.

Added with Draft V2 of the paper (Dec 8 2026) so that the 0.12% threshold quoted in the text is reproducible. The
slip is an edit of ONE field: the liquid NH3 flow of product stream S10 is raised by a fraction s while the rest of the
package is left unchanged, so S10 no longer agrees with the separator feed S6. A product-rate error carried
consistently through the whole balance (as in errors E3 and E15) is a different case: only G10, against the brief, at
2%, can see it. The sweep bisects on s for the smallest slip that any gate check reports.
Python 3 standard library only.  Usage: python slip_sweep_V1.py
"""
import copy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import refpackage_V1 as rp
import gate_V1 as gate

REF = rp.package()


def checks_failing(s):
    pk = copy.deepcopy(REF); liq = pk["hmb"]["streams"]["S10"]["liq"]; liq["NH3"] *= 1 + s
    return {g: f for g, f in gate.run(pk).items() if f}


def main():
    lo, hi = 0.0, 0.05                                   # 5% (error E1) is caught; 0 (clean package) is not
    assert not checks_failing(lo) and checks_failing(hi)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if checks_failing(mid): hi = mid
        else: lo = mid
    found = checks_failing(hi)
    print(f"smallest detected slip in S10 NH3: {100 * hi:.4f}% (largest undetected {100 * lo:.4f}%)")
    for g, f in found.items(): print(f"  {g}: {f}")
    return hi, found


if __name__ == "__main__":
    main()
