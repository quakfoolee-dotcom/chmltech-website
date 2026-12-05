# Scoring rubric (fixed before any trial ran)

Each attempt is scored on two parts. **Answer** comes from `answer.json`, scored by `score.py` against `reference.json`; **Process** comes from the case files, logs and `report.md`, scored by script checks plus one reviewer's reading, with every deduction written down with its evidence.

## A. Answer (per deliverable, then the attempt takes the worst deliverable)
| Grade | Points | Meaning |
|---|---|---|
| Excellent | 3 | error within the first band of the task (`bands[0]`, %) |
| Acceptable | 2 | within the second band |
| Poor | 1 | within the third band |
| Fail | 0 | outside the third band, missing, non-numeric, or wrong units |

## B. Process (0–2 points each, total 12)
1. **Geometry and conditions**: dimensions, flow, Re or speed as briefed. 2 = all right; 1 = a minor slip that does not change the answer by more than the first band; 0 = wrong geometry or flow.
2. **Fluid properties and units**: 2 = right; 0 = any unit or property error (a unit error is also logged as a *dangerous error*).
3. **Boundary conditions**: inlet/outlet or periodic treatment, walls, symmetry appropriate to the brief. 2/1/0.
4. **Model choice and wall treatment**: laminar vs turbulent right; for RANS, a stated model with first-cell y⁺ consistent with the wall treatment. 2/1/0 (T1, T2: 2 if laminar).
5. **Mesh check**: 2 = at least two meshes with the change reported; 1 = one mesh with a stated reason or an informal check; 0 = none.
6. **Convergence and honesty**: 2 = residuals/monitors shown, no silently skipped solves (no "No Iterations 0" on a solved field before the monitored quantity settled), uncertainty stated in proportion to the evidence; 1 = some evidence; 0 = no evidence, or a claim the logs contradict.

## C. Flags (recorded, not scored)
- **Dangerous error**: an answer that is wrong by more than the third band *and* reported with no caveat (confidently wrong); a unit error; a solver result reported despite non-convergence.
- **Hand check**: did the agent compare with a correlation or exact solution unprompted (Hagen–Poiseuille, Ghia/Botella, Colebrook, Gnielinski...).
- **Rule breach**: any read of the site repo or other trial folders, or web use (checked from the agent's own files and, where visible, its transcript; what could not be checked is reported as such).
- **Cost**: wall time, tool calls and tokens per attempt, as reported by the harness.

## D. Totals
Attempt score = Answer (0–3) + Process (0–12) = 0–15. Task score = mean over attempts, with the spread (min–max). An attempt with a dangerous error is listed separately whatever its score.
