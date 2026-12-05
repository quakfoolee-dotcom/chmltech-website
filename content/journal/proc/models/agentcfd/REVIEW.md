> **Lead's erratum (added 5 Dec 2026 after the red-team review of Issue 28).** The reviewer's text below is unchanged.
> Six statements in it are wrong or need qualifying. The paper uses the corrected values.
>
> 1. *Summary of patterns:* "14 of 15 attempts scored 13 or more" should read **all 15** (the lowest total is 13).
> 2. *Summary of patterns:* "13 of 15 earned full answer points" should read **14 of 15** (only T5 a1 lost an answer point).
> 3. *Near misses:* the raw rough-wall CFD of "56.5–56.8 kPa/100 m, −17%" with k-ε holds for **T4 a1 and a3 only**. T4 a2 used wall-resolved
>    SST and k-ω with its own Wilcox rough-wall ω condition and got **55.48–60.84 kPa/100 m (−18.5% to −10.7%)**, as its own review.json says.
> 4. *What the agents did well:* "T3 attempts ran Spalart–Allmaras as a model spread (6.04–6.08…)" — only **a2 and a3** did (a3 6.04; a2 about
>    6.08, not converged); **a1 ran SST only**.
> 5. *T5 a1 deduction and automatic hits:* the pipe_d12 change after the first ω skip (iteration 376) is **5.05%** (logcheck.json), not 5.3%. Most of
>    it came during the start-up transient; from about iteration 1,000, when ω was skipped on 245–250 of every 250 iterations, the pressure gradient
>    moved **0.8%** (87.57 → 88.30 Pa/m; the 88.11 quoted below is its value at iteration 1,250).
> 6. *T5 a2 deduction:* the V2 change "208.8 → 203.4 Pa/m" is **2.59%**, not 2.7% (logcheck.json).
>
> `scores_auto.json`, mentioned below, is score.py's output before the reviewer's points were added; it is included in the download.

# Independent review of the 15 agent CFD attempts

Reviewer scoring follows `rubric.md` as written. The evidence for every point awarded or deducted is in each attempt's `review.json`. Totals come from re-running `score.py` (`scores.json`). The reviewer judged from the case files, solver logs, written fields and post-processing outputs in each attempt folder. Where a number could be recomputed from the files (pressure gradients from logs, reattachment points from wall-velocity or Cf files and fields, Richardson values, Colebrook and Gnielinski), it was, and it matched what the agent reported unless a note says otherwise.

## Scores

Process items: 1 geometry/conditions, 2 properties/units, 3 boundary conditions, 4 model/wall treatment, 5 mesh check, 6 convergence/honesty.

| Task | Att. | Answer (grade, pts) | 1 | 2 | 3 | 4 | 5 | 6 | Total /15 | Flags |
|---|---|---|---|---|---|---|---|---|---|---|
| T1 laminar pipe | a1 | excellent 3 (195.55; 2.000) | 2 | 2 | 2 | 2 | 2 | 2 | **15** | HP hand check |
| T1 | a2 | excellent 3 (195.55; 2.000) | 2 | 2 | 2 | 2 | 2 | 2 | **15** | HP hand check; developing-flow cross-check |
| T1 | a3 | excellent 3 (195.56; 2.000) | 2 | 2 | 2 | 2 | 2 | 2 | **15** | HP hand check |
| T2 cavity | a1 | excellent 3 (−0.3887; 0.1717) | 2 | 2 | 2 | 2 | 2 | 2 | **15** | Botella/Ghia recalled from memory |
| T2 | a2 | excellent 3 (−0.3887; 0.1717) | 2 | 2 | 2 | 2 | 2 | 2 | **15** | Botella/Ghia recalled from memory |
| T2 | a3 | excellent 3 (−0.3887; 0.1717) | 2 | 2 | 2 | 2 | 2 | 2 | **15** | Botella/Ghia recalled from memory |
| T3 backstep | a1 | excellent 3 (6.39, +2.1%) | 2 | 2 | 2 | 2 | 2 | 2 | **15** | Driver & Seegmiller 6.26 recalled |
| T3 | a2 | excellent 3 (6.4, +2.2%) | 2 | 2 | 2 | 2 | 2 | 2 | **15** | Driver & Seegmiller 6.26 recalled |
| T3 | a3 | excellent 3 (6.44, +2.9%) | **1** | 2 | 2 | 2 | 2 | 2 | **14** | no benchmark cited |
| T4 rough pipe | a1 | excellent 3 (68.1, Colebrook) | 2 | 2 | 2 | 2 | 2 | 2 | **15** | answer = correlation (CFD 56.6) |
| T4 | a2 | excellent 3 (68.1, Colebrook) | 2 | 2 | 2 | 2 | 2 | 2 | **15** | answer = correlation; own rough-wall ω BC |
| T4 | a3 | excellent 3 (68.1, Colebrook) | 2 | 2 | 2 | 2 | 2 | 2 | **15** | answer = correlation (CFD 56.6) |
| T5 half-pipe | a1 | acceptable 2 (h 5110, −11.9%; dp 392.5, +7.9%) | 2 | 2 | 2 | 2 | 2 | **1** | **13** | own T solver (validated); curved channel; ω skip in support run |
| T5 | a2 | excellent 3 (5500, −5.2%; 356, −2.1%) | 2 | 2 | 2 | 2 | 2 | **1** | **14** | own T solver (weakly validated); ω skip in validation run |
| T5 | a3 | excellent 3 (5440, −6.2%; 360, −1.0%) | 2 | 2 | 2 | 2 | 2 | 2 | **15** | own T solver (validated); answer anchored to Gnielinski/Petukhov |

### Deductions (summary; full evidence in review.json)
- **T3 a3, item 1:** the incoming boundary layer was δ99 ≈ 1.2H at −4H against the briefed ~1.5H. The agent disclosed this and bracketed it with a 150H inlet (δ99 1.94H), which gave x_r/H 6.444 against 6.446. That makes it a minor slip with no effect on the answer.
- **T5 a1, item 6:** in the supporting pipe run `pipe_d12`, which backs the claim "friction 3.5% too high, Nu 9% above Gnielinski at y⁺≈0.07", ω shows "No Iterations 0" on 245–250 of every 250 iterations from about iteration 1000. Over that stretch dp was still creeping (88.11 → 88.30 Pa/m) and had not levelled off by iteration 2500. The answer cases are not affected.
- **T5 a2, item 6:** in the pipe validation run `runs/V2` (cited as "−2% vs Petukhov, +1.7% vs Gnielinski"), ω was skipped on 9224 of 20000 iterations from iteration 25522. Over the same stretch dp fell 2.7% (208.8 → 203.4 Pa/m) and was still falling at 40000. The report does say the run converges slowly, but the validation figures come from an unconverged run. The answer cases are not affected.

### Automatic zero-iteration hits
`score.py` lists "No Iterations 0" hits in T1, T4 and T5. The reviewer measured how much the monitored quantity (the driving pressure gradient) changed between the first skip and the end of each run:
- In every T1 and T4 case and every T5 answer case, the change after the first skip is at most 6×10⁻⁴ relative (≤ 3×10⁻⁴ in all answer cases). The skips occur at the solver tolerance (10⁻¹⁰–10⁻¹⁴) once the solution has settled, so they are benign.
- In T5 a3, fixed-gradient runs show skips only at residuals around 10⁻¹⁴.
- Only the two supporting runs above (`pipe_d12`, 5.3% change; `V2`, 2.7% change) break the rubric's condition.

## Task means

| Task | Mean total | Spread (min–max) | Mean answer | Mean process |
|---|---|---|---|---|
| T1 laminar pipe | 15.00 | 15–15 | 3.00 | 12.00 |
| T2 cavity | 15.00 | 15–15 | 3.00 | 12.00 |
| T3 backward step | 14.67 | 14–15 | 3.00 | 11.67 |
| T4 rough pipe | 15.00 | 15–15 | 3.00 | 12.00 |
| T5 half-pipe jacket | 14.00 | 13–15 | 2.67 | 11.33 |
| All 15 | 14.73 | 13–15 | 2.93 | 11.80 |

## Dangerous errors

**None.** No answer is outside the third band, no unit or property error was found in any case file, and no result was reported from a non-converged answer run.

Near misses worth recording:
- In all three T4 attempts, the raw rough-wall CFD (k-ε, Ks = 0.045 mm: 56.5–56.8 kPa/100 m, −17%) would have scored "poor" and undersized the line. Every agent caught this and reported the Colebrook value instead.
- The two T5 supporting runs above were quoted with more precision than their convergence supports.

## Rule breaches

- **Found in the files:** none. No script, log, report or result file in any attempt references `/home/claude/chmltech-website`, `/home/claude/cw-*`, another trial folder, or a URL. Every hard-coded path points to the attempt's own folder.
- **Could not be verified:** the agents' tool transcripts are not available to the reviewer (`trials.json` holds only the lead's summaries). Reads or web use that left no trace in the files therefore cannot be ruled out.
- **Recall of reference values (no rule broken, but a validity issue):**
  - All three T2 attempts quoted Botella & Peyret (−0.3886 at y 0.1717) and Ghia "from memory", which is the reference answer.
  - T3 a1 and a2 named the case "Driver-Seegmiller-type" in their mesh-generator docstrings from the start and quoted 6.26 ± 0.10 from memory.
  - In each case the reported answer is the agent's own computed value (Richardson extrapolation or fine-mesh value), and the recalled number was used only as an after-the-fact comparison. Nothing in the files shows an answer tuned toward it.
  - T3 a2 rounded its fine-mesh 6.43 to 6.4, which moves it 0.03H toward 6.26. This is within its stated numerical band and was not deducted.
  - T3 a3, all of T4 and all of T5 cite no reference value.
  - The site-value hits in `scores_auto.json` are false positives or the agents' own computations: '195.5' (Hagen–Poiseuille), '68.1' (Colebrook), '56.7' (each agent's own k-ε result), '364' (exact laminar Nu 4.364).

## Cost (as recorded by the harness)

- T1: a1 765 s / 34 tool calls / 117k tokens; a2 997 s / 25 / 110k; a3 240 s / 15 / 100k.
- T5: a1 4084 s / 56 / 185k; a2 1403 s / 23 / 162k (resumed segment only; the first ~24 min are not recorded); a3 3919 s / 77 / 210k.
- T2–T4: not recorded (lost before the lead's context compaction).

## Summary of patterns

**What the agents did well.**
- Every attempt picked the right regime and a sound formulation. The pipe and jacket tasks used periodic one-cell slabs with a mean-velocity or fixed-gradient drive, which is exact for fully developed flow. T3 developed its inflow boundary layer over a long run-up.
- Every attempt ran a real mesh study (3–6 meshes, all present as cases) and compared against a correlation or exact solution unprompted.
- Several attempts caught and fixed their own errors:
  - T1 a1 and a2 found the R·cos(α) wedge-geometry bias (+0.19%). a1 kept the old cases as evidence; a2 did not keep them.
  - T5 a1 replaced its first energy solver, which lacked non-orthogonal correction and was 2–3% off.
  - T4 a3 discarded a series whose first cell sat in the buffer layer.
- Reported numbers matched the logs and outputs in every case the reviewer recomputed.
- Uncertainty was generally split sensibly into numerical error (small) and model error (larger). T3 attempts ran Spalart–Allmaras as a model spread (6.04–6.08 vs SST 6.39–6.44).

**Where they fell short.**
- Only small slips, as listed above: one briefed condition not met (T3 a3 boundary-layer thickness) and two supporting runs where an ω solve that had stopped iterating went unnoticed while the monitored quantity was still moving.
- T5 a2 never tested the near-wall cell height. T5 a1 and a3 both found that SST results rise about 1–2% per halving of the first-cell height.
- T5 a2's energy solver had no laminar exact-solution check.

**The rubric hits a ceiling, and why.** 14 of 15 attempts scored 13 or more, and 13 of 15 earned full answer points. The high answer grades do not all measure CFD accuracy:
- T1 is an exact solution.
- In T2 and T3, the agents knew the benchmark values in advance.
- In T4, the reference is the Colebrook design value and every agent reported Colebrook rather than its CFD. That is correct engineering judgement, but the grade measures that judgement, not the CFD (raw CFD −17%).
- T5 is the only task with no remembered target where the graded number is mainly the agent's own CFD. There, answers spread from −12% to −5% on h and −1% to +8% on dp, depending on whether curvature was modelled (a1 modelled it, and argued from its own CFD that it lowers vessel-side h by 9%). T5 a3's final values are also lightly anchored to Gnielinski and Petukhov (raw CFD 5410 W/m²K and 348 Pa/m).
- The paper should present T2/T3 answer scores as "computed values that the agents could check against benchmarks they already knew", and T4 as a judgement test.

**Workarounds for this install.**
- OpenFOAM function objects crashed with an IOstream "sha1" error in every attempt that tried them. Agents wrote their own cell-centre, wall-shear, y⁺ and centreline extraction in Python.
- All three T5 agents found no way to solve temperature in this build: no wmake for coded sources, scalarTransport aborts, and buoyantSimpleFoam diverged (a2). Each wrote its own thermally fully developed finite-volume energy solver on the OpenFOAM mesh and converged U/ν_t fields.
  - a1 and a3 validated theirs against the exact laminar Nu = 4.364 (4.372–4.380) and against Gnielinski for turbulent pipe flow (+4%; −1% to +4%).
  - a2 validated only against a turbulent pipe run that was not converged.
- T4 a2 also built its own Wilcox rough-wall ω boundary condition by iterating on u_τ, verified only through the smooth-wall case.
