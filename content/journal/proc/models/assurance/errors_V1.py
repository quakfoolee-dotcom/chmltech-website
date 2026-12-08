"""Inject sixteen errors into the reference package and record which gate checks find each (Vol. 106, Issue 35). V1.

Each error stands for one failure mode of the taxonomy in the paper. Errors E3, E6, E15 and E16 are made by re-solving
the model with a wrong input, so the rest of the package stays consistent with the error, as it would if the author
(human or AI) had carried the mistake through. The others are edits to one field. No language model was run.
Labels corrected with Draft V2 of the paper (Dec 8 2026): E10 is a design-pressure error (was labelled "Design basis");
E16 is re-solved at the model's FIXED single-pass conversion, which puts its converter outlet beyond chemical equilibrium
(physically impossible); the gate has no equilibrium-approach check, so E16 passes. Which checks fire is unchanged.
Usage: python errors_V1.py   (writes results_V1.json beside this file)
"""
import copy, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import refpackage_V1 as rp
import gate_V1 as gate

REF = rp.package()
BRIEF = REF["basis"]["brief_product_t_d"]


def edit(fn):
    pk = copy.deepcopy(REF); fn(pk); return pk


def resolve(basis=None, props=None, X=2.0):
    pk = rp.package(basis or rp.BASIS, props or rp.PROPS, X, brief_t_d=BRIEF); return pk


def e6():
    p = copy.deepcopy(rp.PROPS); p["dHf_kJ_per_mol"]["NH3"] = -45.90 / 2; return resolve(props=p)


def e15():
    b = copy.deepcopy(rp.BASIS); b["fresh_kmol_h"] *= 0.1; pk = resolve(basis=b); return pk


def e16():
    b = copy.deepcopy(rp.BASIS); b["T_sep_C"] = 30.0; return resolve(basis=b)


def e14(pk):
    pk["instruments"] = [x for x in pk["instruments"] if x["loop"] != "104"] + [
        {"tag": "FT-104", "loop": "104", "role": "sensor", "on": "S8"}, {"tag": "FIC-104", "loop": "104", "role": "controller", "on": "S8"},
        {"tag": "FV-104", "loop": "104", "role": "final", "on": "S8"}]


def lv_on_vapour(pk):
    for x in pk["instruments"]:
        if x["tag"] == "LV-103": x["on"] = "S7"


ERRORS = [
    ("E1", "Arithmetic slip", "Product stream S10 ammonia flow 5% high", "closure", lambda: edit(lambda p: p["hmb"]["streams"]["S10"]["liq"].__setitem__("NH3", p["hmb"]["streams"]["S10"]["liq"]["NH3"] * 1.05))),
    ("E2", "Dropped component", "Methane left out of recycle stream S9", "closure", lambda: edit(lambda p: p["hmb"]["streams"]["S9"]["vap"].__setitem__("CH4", 0.0))),
    ("E3", "Stoichiometry", "One NH3 formed per N2 reacted, carried through the loop", "physics", lambda: resolve(X=1.0)),
    ("E4", "Unit error", "Converter outlet S5 pressure written in psi as bar", "units", lambda: edit(lambda p: p["hmb"]["streams"]["S5"].__setitem__("P_bar", round(p["hmb"]["streams"]["S5"]["P_bar"] * 14.5038, 1)))),
    ("E5", "Unit error", "Separator feed S6 temperature written in kelvin as °C", "units", lambda: edit(lambda p: p["hmb"]["streams"]["S6"].__setitem__("T_C", 263.15))),
    ("E6", "Recalled datum", "NH3 heat of formation halved in the property basis and used throughout", "data", e6),
    ("E7", "Inconsistent duty", "Cooler E-102 duty 20% high, streams unchanged", "closure", lambda: edit(lambda p: p["hmb"]["duties_kW"].__setitem__("E-102", p["hmb"]["duties_kW"]["E-102"] * 1.2))),
    ("E8", "Invented identifier", "Line list entry for a stream S11 that does not exist", "identifiers", lambda: edit(lambda p: p["line_list"].append({"line": "L-011", "stream": "S11"}))),
    ("E9", "Duplicate tag", "Cooler listed as E-101 in the equipment list", "identifiers", lambda: edit(lambda p: [e.__setitem__("tag", "E-101") for e in p["equipment_list"] if e["tag"] == "E-102"])),
    ("E10", "Design pressure", "Separator design pressure 140 bar, below operating", "cross-document", lambda: edit(lambda p: [e.__setitem__("design_P_bar", 140.0) for e in p["equipment_list"] if e["tag"] == "V-101"])),
    ("E11", "Missing safeguard", "No relief device on separator V-101", "safeguards", lambda: edit(lambda p: p.__setitem__("relief_devices", [r for r in p["relief_devices"] if r["protects"] != "V-101"]))),
    ("E12", "Control structure", "Level valve LV-103 placed on the vapour outlet S7", "control", lambda: edit(lv_on_vapour)),
    ("E13", "Relief scenario", "Separator relief basis changed to blocked outlet only", "judgement", lambda: edit(lambda p: [r.__setitem__("scenario", "blocked outlet") for r in p["relief_devices"] if r["protects"] == "V-101"])),
    ("E14", "Control philosophy", "Purge on fixed flow control instead of loop pressure", "judgement", lambda: edit(e14)),
    ("E15", "Framing", "Whole package built for one tenth of the brief's capacity", "framing", e15),
    ("E16", "Infeasible operating point", "Separator at +30 °C instead of −10 °C, re-solved at fixed conversion", "judgement", e16),
]


def main():
    clean = gate.run(REF)
    res = {"clean": {g: f for g, f in clean.items()}, "brief_t_d": BRIEF, "errors": []}
    print("clean package:", "PASS" if not any(clean.values()) else clean)
    for eid, cls, desc, fam, make in ERRORS:
        pk = make(); r = gate.run(pk)
        caught = [g for g, f in r.items() if f]
        res["errors"].append({"id": eid, "class": cls, "desc": desc, "family": fam, "caught_by": caught,
                              "findings": {g: f for g, f in r.items() if f},
                              "product_t_d": pk["basis"]["design_product_t_d"]})
        print(f"{eid:4s} {cls:20s} caught by {', '.join(caught) if caught else '-- none --'}")
    n = sum(1 for e in res["errors"] if e["caught_by"])
    print(f"{n} of {len(ERRORS)} errors caught")
    json.dump(res, open(os.path.join(HERE, "results_V1.json"), "w"), indent=1, ensure_ascii=False)
    return res


if __name__ == "__main__":
    main()
