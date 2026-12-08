# Assurance gate for process design packages — Chmltech Online Journal, Vol. 106, Issue 37

Companion files for *Where AI Fits in Process Design: A Capability Map and an Assurance Gate for PFDs, P&IDs and Mass and Energy Balances*.

| File | What it is |
|---|---|
| `refpackage_V1.py` | Builds the reference design package for a simplified ammonia synthesis loop (PFD topology, H&MB, duties, property basis, equipment, line, instrument and relief lists) and writes `reference_package_V1.json`. |
| `gate_V1.py` | The assurance gate: 15 deterministic checks (G1–G15). `python gate_V1.py reference_package_V1.json` prints PASS/FAIL per check; exit status 1 on any failure. `--brief-t-d 190` checks the product rate against your own brief. |
| `errors_V1.py` | Injects the 16 errors E1–E16 of the paper and writes `results_V1.json` (which checks found each). |
| `slip_sweep_V1.py` | Finds the smallest single-field slip in the product ammonia flow (S10) that the gate reports (0.1215%, G4 at V-101). Added Dec 8 2026 so that the 0.12% quoted in the paper is reproducible. |
| `eqcheck_V1.py` | Checks the converter outlet against the ammonia synthesis equilibrium (Gillespie–Beattie correlation) for the clean package and for E16. Added Dec 8 2026. |
| `reference_package_V1.json`, `results_V1.json` | Outputs as used in the paper. |

Python 3, standard library only. No language model is called by any file.

**Not a design.** The loop uses ideal-gas enthalpies with constant mean heat capacities (the author's rounded values, acting as means from 25 °C, not NIST values; they put the converter outlet about 6 K high), a latent heat near the normal boiling point applied at −10 °C, Raoult's law for the separator vapour, a pure-ammonia liquid, a fixed single-pass conversion (not equilibrium-limited) and no heat integration. It exists to give the checks something realistic to read.

**Known gaps of gate V1.** The reference property values `REF` in `gate_V1.py` are numerically identical to the package's own basis, so G6 detects departures from the author's basis, not errors in it. The brief used by G10 is stored in the package and was set from the clean solve; supply your own with `--brief-t-d`. There is no equilibrium-approach check (error E16, re-solved at fixed conversion, puts the converter outlet beyond equilibrium and passes every check) and no minimum design temperature check (G12 checks the maximum only). Findings inside G4 come out in set order, so `results_V1.json` is reproducible up to the order of findings within a check.

**Adapting the gate.** The checks read a plain JSON format; the component list, property values (`REF` in `gate_V1.py`), equipment types that need relief and tolerances are at the top of the file. Replace the gate's reference properties with values from your own property package before relying on G6.

## Changelog
- V1 (Dec 2026): first issue with the paper.
- V1, revised Dec 8 2026 (paper Draft V2, after red-team review): added `slip_sweep_V1.py` and `eqcheck_V1.py`; corrected the property-basis comments in `refpackage_V1.py` and `gate_V1.py` (heat capacities are the author's values, means from 25 °C, not NIST values; gate reference equals the package basis); relabelled E10 "Design pressure" (was "Design basis") , E16's description "re-solved at fixed conversion" and its class "Infeasible operating point" (was "Design choice") in `errors_V1.py` and `results_V1.json`. No numerical result changed: the reference package is byte-identical on rerun and the same checks find the same 13 of 16 errors.

- Dec 8 2026, at integration: the paper is published as Vol. 106, Issue 37 (built as Issue 35; Issues 35 and 36 went to other papers first). References to the series papers renumbered 35-38 to 37-40; files the agents saw are unchanged. No result changed.
