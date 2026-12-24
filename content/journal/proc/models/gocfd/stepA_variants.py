"""Writes lumped_stepA_variants.json: the step-A (dissolution) rise of the lumped model of Le et al. 2023 for the central
inputs and two bath variants (M2 of the red-team report): the bath at the measured start temperature, 26.1 C, and no bath
(UA_A = 0.2 W/K to still air at the measured start temperature, 26.1 C). Run: python3 -I stepA_variants.py  (seconds)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lumped as L

HERE = os.path.dirname(os.path.abspath(__file__))
VARIANTS = {"A_bath_at_start_26.1": dict(T_bath=26.1), "A_no_bath_UA0.2": dict(UA_A=0.2, T_bath=26.1), "A_central": {}}

if __name__ == "__main__":
    out = {}
    for name, change in VARIANTS.items():
        tm, T = L.simulate(dict(L.CENTRAL, **change))
        out[name] = L.peaks(tm, T)["A_rise"]
    json.dump(out, open(os.path.join(HERE, "lumped_stepA_variants.json"), "w"), indent=1)
    print(out)
