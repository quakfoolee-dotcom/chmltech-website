# Energy balance benchmark — Chmltech Online Journal, Vol. 106, Issue 40

Companion files for *Energy Balances and Property Data: Does Claude Know Its Steam Tables?*

| File | What it is |
|---|---|
| `PROBLEMS_GIVEN_V1.md`, `PROBLEMS_OWN_V1.md` | The eight problems E1-E8, with and without printed property data (written by `make_problems_V1.py` from one template). E3's data include a deliberate distractor, an unlabelled latent heat (2257 kJ/kg, the 1 atm value) that does not apply at 10 bar; E4's heat capacities carry a wrong range label (see Known issue); E8 is physically impossible. |
| `TASK_V1.md`, `prompts_V1.md` | Task sheet given to every agent; run conditions and the verbatim prompts of the three conditions. |
| `refsolve_V1.py` | References: true values from IAPWS-95 (CoolProp, cross-checked against IAPWS-IF97), air from CoolProp, ideal-gas heat capacities from CoolProp, JANAF heat of formation of NH3 (-45.90 kJ/mol, as listed in the NIST WebBook); and the same calculations from the printed data. Writes `references_V1.json` and `given_data_V1.json`. |
| `score_V1.py`, `validate_scorer_V1.py` | Scorer (results by condition, supplied property values, E3 distractor, E8 feasibility) and its check against references and planted errors. `python score_V1.py answers/own/haiku_r1 own` |
| `answers/<condition>/<model>_r<n>/E1.json … E8.json` | All 144 answers of Claude Haiku, Sonnet and Opus 5.5, two runs per condition (given, own, code), unedited. |
| `scripts_agents/<model>_r<n>/` | Scripts written by the with-code sessions. |
| `scores_V1.json`, `precision_V1.json`, `stats_V1.json`, `run_times_V1.json` | Scores, largest errors, Clopper-Pearson intervals and session times as used in the paper. |
| `derive_stats_V2.py`, `stats_V2.json` | Recomputes `precision_V1.json` and `stats_V1.json` exactly (they had no script in V1) and adds the V2 figures: largest recalled-property error split into steam/water, saturation temperatures and the rest; per-session and per-problem intervals and one-sided bounds; the E4 sensitivity to the heat-capacity basis and to the heat of formation of NH3 (JANAF, CODATA, NBS 1982, ATcT); the independent-library cross-checks of the with-code sessions. `python derive_stats_V2.py` |
| `gapcounts_V1.py`, `gapcounts_V1.json` | What each session said about E8 (maximum duty, hot outlet, larger cold flow), E3 (the 1 atm latent heat) and the E4 heat capacities, as read by the author from every `open_questions` text; the script checks each quoted phrase against the answer file and writes the counts used in the paper. `python gapcounts_V1.py` |
| `en_sheet_V1.py`, `EN_sheet_V1.drawio`, `EN_sheet_V1.svg` | Figure 1: the eight problems as one sheet with one session's answers (uses `pfd_sheet_V3.py` from the Issue 38 package, included). |

## Known issue in the problem file (disclosed, not corrected)

In `PROBLEMS_GIVEN_V1.md`, E4 labels the printed heat capacities (H2 29.2, N2 30.4, NH3 43.0, Ar 20.8, CH4 48.0 kJ/(kmol K)) as "mean ideal-gas heat capacities over the range of the bed". That label is wrong. The values are the property basis of the Issue 37 package (`models/assurance/refpackage_V1.py`, documented there as 300-800 K means), so they apply from about 25 °C. The true means over the bed (380 °C to 508.8 °C, CoolProp Cp0) are NH3 48.6 and CH4 59.1. On the 25 °C formation route that every given-data agent used, the printed values put the outlet at 514.8 °C, 6 K above the true 508.8 °C; constants averaged over the bed, used with the heat of reaction at the inlet temperature, give the true value. The file is kept exactly as the agents saw it; `stats_V2.json` (`e4`) holds the numbers.

The true reference uses the JANAF heat of formation of NH3, -45.90 kJ/mol (NIST WebBook). The WebBook also lists -45.94 +/- 0.35 (CODATA); the Active Thermochemical Tables v1.220 give -45.554 +/- 0.029 (v1.228 is cited elsewhere but its page could not be opened, so its value is not used). Against ATcT the reference heat of reaction is 0.8% high and the E4 outlet 0.8 K high; no verdict changes at the 1 % / 2 K bands.

The scorer's own-data band was tightened from 2 % to 1 % after the planted-error check (Issue 40, Section 2.3). The first version of the scorer and the time of that change were not kept in this package.

Requirements: Python 3 with NumPy, SciPy, CoolProp and iapws.

## Changelog
- V2 (Dec 8 2026): revision after the red-team reviews of the paper. Added `derive_stats_V2.py` -> `stats_V2.json` and `gapcounts_V1.py` -> `gapcounts_V1.json`; added the "Known issue" notes above (E4 heat-capacity label, NH3 heat of formation, scorer tightening). No problem, task, answer, reference or score file was changed; the scores are as in V1.
- V1 (Dec 2026): first issue with the paper.

- Dec 8 2026, at integration: the paper is published as Vol. 106, Issue 40 (built as Issue 38; Issues 35 and 36 went to other papers first). References to the series papers renumbered 35-38 to 37-40; files the agents saw are unchanged. No result changed.

- V2.1 (Dec 8 2026, after publication): Figure 1 split into two sheets for legibility, `en_sheet_V2.py` writes `EN_sheet_E1-E4_V2` and `EN_sheet_E5-E8_V2` (.svg, .drawio); the paper now shows them as Figures 1 and 2 (property errors Figure 3, converter outlet Figure 4). Panel drawings and values unchanged; panel text one size larger. `en_sheet_V1.py` and its single-sheet outputs are kept as the record of the first published version. No result changed.
- V2.2 (Dec 9 2026): E3 steam outlet now leaves the top of the drum dome (it was drawn offset beside the dome).
