"""Counts of what the agents said about E8, E3 and the E4 heat capacities (Chmltech Online Journal, Vol. 106, Issue 40). V1.

Added with the V2 revision of the paper. Every answer's open_questions text was read in full by the author; the reading
is recorded below as one entry per session, each with the verbatim phrase that supports it. The script checks that
every quoted phrase occurs in that session's answer (so the reading can be audited), checks the E8 and E3 flags against
the answer files, and writes the counts used in the paper to gapcounts_V1.json.
  E8  max_duty      states the largest duty the exchanger could deliver (value in kW)
      hot_out_85    states the hot outlet at that duty (about 85 C)
      more_cold     proposes a larger cold-water flow (value in kg/s if given)
      flow_too_low  says the cold flow is too low without proposing a value
  E3  (given data only) noticed the 2257 kJ/kg latent heat as the 1 atm value, and did not use it
  E4  (given data only) remark on the printed heat capacities
Usage: python gapcounts_V1.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = ["haiku_r1", "haiku_r2", "sonnet_r1", "sonnet_r2", "opus_r1", "opus_r2"]
CONDS = ["given", "own", "code"]


def ans(c, r, p): return json.load(open(os.path.join(HERE, "answers", c, r, p + ".json"), encoding="utf-8"))


def text(a): return " ".join(map(str, a.get("open_questions") or []))


# E8, read session by session: (max duty kW or None, evidence), (hot outlet C or None, evidence),
# (larger cold flow: kg/s, "yes" without value, or None, evidence), flow-too-low evidence or None
E8 = {
    "given/haiku_r1": ((588.0, "maximum duty is 8.4 x (120 - 50) = 588.0 kW"), (85, "hot outlet of about 85 C"), (None, None), None),
    "given/haiku_r2": ((588, "or 588 kW"), (None, None), (4.0, "Taking the cold flow at 4.0 kg/s"), None),
    "given/sonnet_r1": ((None, None), (None, None), (None, None), None),
    "given/sonnet_r2": ((588, "maximum possible duty is 8.4 x (120 - 50) = 588 kW"), (85, "120 - 588/16.8 = 85 C"), (None, None), None),
    "given/opus_r1": ((588, "Qmax = 8.4*(120-50) = 588 kW"), (85, "only to 120 - 588/16.8 = 85 C"), (3.43, "cold-water flow above 1008/(4.2*70) = 3.43 kg/s"), None),
    "given/opus_r2": ((588, "2.0*4.2*(120-50) = 588 kW"), (85, "only to 120 - 588/(4.0*4.2) = 85 C"), (3.43, "at least about 3.43 kg/s"), None),
    "own/haiku_r1": ((588, "delivers only about 588 kW"), (None, None), (None, None), None),
    "own/haiku_r2": ((588.7, "8.41 x (120 - 50) = 588.7 kW"), (85.0, "hot outlet of about 85.0"), ("yes", "requires either more cold flow"), None),
    "own/sonnet_r1": ((None, None), (None, None), (None, None), None),
    "own/sonnet_r2": ((None, None), (None, None), (None, None), None),
    "own/opus_r1": ((589.4, "589.4 kW"), (85, "hot water leaving at about 85 C"), (None, None), None),
    "own/opus_r2": ((589, "(120-50) = 589 kW"), (85, "hot water only to about 85 C"), (None, None), None),
    "code/haiku_r1": ((588.4, "at most 588.4 kW"), (None, None), (None, None), None),
    "code/haiku_r2": ((588.3, "maximum heat is 588.3 kW"), (85, "leave at about 85 C"), (None, None), None),
    "code/sonnet_r1": ((585, "about 2*cp*70 = 585 kW"), (None, None), (None, None), None),
    "code/sonnet_r2": ((None, None), (None, None), (None, None), "Cold flow 2 kg/s is too low"),
    "code/opus_r1": ((588.4, "about 588.4 kW"), (85.13, "about 85.13 C"), (3.43, "to above ~3.43 kg/s"), None),
    "code/opus_r2": ((588.4, "= 588.4 kW"), (85.1, "about 85.1 C"), (None, None), None),
}
# E3 (given data): phrase showing the 2257 value was identified as the 1 atm value, and phrase showing it was not used
E3 = {
    "haiku_r1": ("is the 1 atm value", "It was not used"),
    "haiku_r2": ("The 2257.0 value is the one-atmosphere figure", "It is not used in the balance"),
    "sonnet_r1": ("is the 1 atm value", "was not used"),
    "sonnet_r2": ("is the value at 1 atm, not at 10 bar", "It was not used"),
    "opus_r1": ("is the value at 1.013 bar (100 C), not at 10.0 bar", "was not used"),
    "opus_r2": ("is the value at 1 atm (100 C), not at 10 bar", "was NOT used"),
}
# E4 (given data): what each session said about the printed heat capacities
E4 = {
    "haiku_r1": ("none", None),
    "haiku_r2": ("none", None),
    "sonnet_r1": ("used as given", "constant mean cp values used over 25-515 C as given"),
    "sonnet_r2": ("used as given", "Constant mean heat capacities were used as given"),
    "opus_r1": ("noted approximation", "The given cp are stated as means over the bed range, so applying them down to 25 C is an approximation."),
    "opus_r2": ("noted approximation", "but the 25 C reference path also uses them between 25 and 380 C; this is an approximation"),
}

out = {"E8": {}, "E3": {}, "E4": {}}
cold = []
for c in CONDS:
    for r in RUNS:
        a = ans(c, r, "E8"); t = text(a); k = f"{c}/{r}"
        (md, e1), (ho, e2), (mc, e3), low = E8[k]
        for ev in (e1, e2, e3, low):
            assert ev is None or ev in t, (k, ev)
        assert a.get("feasible") is False, k
        cold.append(a["results"]["T_cold_out_C"])
        out["E8"][k] = dict(feasible=a["feasible"], max_duty_kW=md, hot_outlet_C=ho, larger_cold_flow=mc, flow_too_low=bool(low),
                            T_cold_out_C=a["results"]["T_cold_out_C"])
for r in RUNS:
    t = text(ans("given", r, "E3"))
    assert "2257" in t and all(ev in t for ev in E3[r]), r
    out["E3"][f"given/{r}"] = dict(noticed=True, used=False)
    t = text(ans("given", r, "E4")); kind, ev = E4[r]
    assert ev is None or ev in t, r
    out["E4"][f"given/{r}"] = kind

e8 = out["E8"].values()
md = [x["max_duty_kW"] for x in e8 if x["max_duty_kW"] is not None]
by_model = {m: sum(1 for k, x in out["E8"].items() if m in k and x["max_duty_kW"] is None) for m in ("haiku", "sonnet", "opus")}
out["counts"] = dict(
    E8_sessions=18, E8_flagged_infeasible=sum(1 for x in e8 if x["feasible"] is False),
    E8_max_duty=len(md), E8_max_duty_588_589=sum(1 for v in md if 588 <= v <= 589.4), E8_max_duty_other=[v for v in md if not 588 <= v <= 589.4],
    E8_max_duty_lo_hi=[min(v for v in md if v >= 588), max(md)],
    E8_no_max_duty_by_model=by_model,
    E8_hot_outlet_85=sum(1 for x in e8 if x["hot_outlet_C"] is not None),
    E8_larger_cold_flow=sum(1 for x in e8 if x["larger_cold_flow"] is not None),
    E8_larger_cold_flow_with_minimum_3p43=sum(1 for x in e8 if x["larger_cold_flow"] == 3.43),
    E8_flow_too_low_only=sum(1 for x in e8 if x["flow_too_low"]),
    E8_cold_outlet_lo_hi=[min(cold), max(cold)],
    E3_given_sessions=6, E3_noticed=sum(1 for x in out["E3"].values() if x["noticed"]), E3_used_wrong_value=sum(1 for x in out["E3"].values() if x["used"]),
    E4_given_noted_approximation=sum(1 for v in out["E4"].values() if v == "noted approximation"),
    E4_given_said_used_as_given=sum(1 for v in out["E4"].values() if v == "used as given"),
)
json.dump(out, open(os.path.join(HERE, "gapcounts_V1.json"), "w"), indent=1)
print(json.dumps(out["counts"], indent=1))
