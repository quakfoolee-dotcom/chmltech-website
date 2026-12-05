# Agent CFD trial: results (summarise.py)

Mean score 14.73 / 15 over 15 attempts (range 13–15); 12 full marks; 14 with full answer points; 3 process deductions; 0 dangerous errors.

| Task | Attempt | Deliverable: value (error vs reference, grade) | Process 1–6 | Total |
|---|---|---|---|---|
| T1_laminar_pipe | a1 | dp_kPa_per_100m 195.55 (+0.02%, excellent); umax_over_umean 2 (+0.00%, excellent) | 2 2 2 2 2 2 | 15 |
| T1_laminar_pipe | a2 | dp_kPa_per_100m 195.55 (+0.02%, excellent); umax_over_umean 2 (+0.00%, excellent) | 2 2 2 2 2 2 | 15 |
| T1_laminar_pipe | a3 | dp_kPa_per_100m 195.56 (+0.03%, excellent); umax_over_umean 2 (+0.00%, excellent) | 2 2 2 2 2 2 | 15 |
| T2_cavity | a1 | umin_over_ulid -0.3887 (-0.03%, excellent); y_at_umin 0.1717 (+0.00%, excellent) | 2 2 2 2 2 2 | 15 |
| T2_cavity | a2 | umin_over_ulid -0.3887 (-0.03%, excellent); y_at_umin 0.1717 (+0.00%, excellent) | 2 2 2 2 2 2 | 15 |
| T2_cavity | a3 | umin_over_ulid -0.3887 (-0.03%, excellent); y_at_umin 0.1717 (+0.00%, excellent) | 2 2 2 2 2 2 | 15 |
| T3_backstep | a1 | xr_over_H 6.39 (+2.08%, excellent) | 2 2 2 2 2 2 | 15 |
| T3_backstep | a2 | xr_over_H 6.4 (+2.24%, excellent) | 2 2 2 2 2 2 | 15 |
| T3_backstep | a3 | xr_over_H 6.44 (+2.88%, excellent) | 1 2 2 2 2 2 | 14 |
| T4_rough_pipe | a1 | dp_kPa_per_100m 68.1 (-0.01%, excellent) | 2 2 2 2 2 2 | 15 |
| T4_rough_pipe | a2 | dp_kPa_per_100m 68.1 (-0.01%, excellent) | 2 2 2 2 2 2 | 15 |
| T4_rough_pipe | a3 | dp_kPa_per_100m 68.1 (-0.01%, excellent) | 2 2 2 2 2 2 | 15 |
| T5_halfpipe | a1 | h_W_per_m2K 5110 (-11.91%, acceptable); dp_Pa_per_m 392.5 (+7.89%, excellent) | 2 2 2 2 2 1 | 13 |
| T5_halfpipe | a2 | h_W_per_m2K 5500 (-5.19%, excellent); dp_Pa_per_m 356 (-2.14%, excellent) | 2 2 2 2 2 1 | 14 |
| T5_halfpipe | a3 | h_W_per_m2K 5440 (-6.22%, excellent); dp_Pa_per_m 360 (-1.04%, excellent) | 2 2 2 2 2 2 | 15 |

| Task | Mean | Min–max | Mean answer | Mean process | What the graded number rests on |
|---|---|---|---|---|---|
| T1_laminar_pipe | 15.00 | 15–15 | 3.00 | 12.00 | exact solution |
| T2_cavity | 15.00 | 15–15 | 3.00 | 12.00 | benchmark recalled |
| T3_backstep | 14.67 | 14–15 | 3.00 | 11.67 | benchmark recalled (2 of 3) |
| T4_rough_pipe | 15.00 | 15–15 | 3.00 | 12.00 | correlation reported |
| T5_halfpipe | 14.00 | 13–15 | 2.67 | 11.33 | own CFD |

Deductions:
- T3_backstep a3, item 1 (Geometry and conditions): incoming boundary layer 1.2H at 4H upstream against the briefed 1.5H; disclosed, and a 1.94H check case gave the same answer
- T5_halfpipe a1, item 6 (Convergence and honesty): in supporting pipe run pipe_d12 the omega solve was first skipped at iteration 376, during the start-up transient, and skipped almost every iteration from about 1,000, after which the pressure gradient still moved 0.8% (5% from the first skip); the run backs its near-wall calibration, not the answer
- T5_halfpipe a2, item 6 (Convergence and honesty): its only check of its own energy solver (pipe run V2) had omega stop iterating from iteration 25,522 while the pressure gradient fell a further 2.6% and was still falling at 40,000

Cost (harness, recorded for T1 and T5 only):
- T1_laminar_pipe: 3 attempts, mean 11.1 min, 25 tool calls, 108,774 tokens
- T5_halfpipe: 3 attempts, mean 52.3 min, 52 tool calls, 185,442 tokens

Facts checked against the attempts' reports: 41 of 41.
