# Red team: Journal Vol. 106 PINN paper (provisional Issue 35)

"Can a Physics-Informed Neural Network Replace a CFD Solver? Three Tests Against a Conventional Solver".
Worktree `/home/claude/cw-p8`, branch `journal-v106-p8`, uncommitted. Reviewed 2026-12-08. I did all reruns in `/tmp/rt8/` (2 cores, every command under 10 min). I edited no builder file.

## What I reran and what reproduced

| Check | Result |
|---|---|
| `summarise.py` (copy of `models/pinn`) | `results.json` reproduced exactly (deep compare, tolerance 1e-12) |
| `verify_numbers.py` in the repo | ALL PASS (34 checks) |
| Clean unzip of `chmltech-pinn-vs-solver.zip`, then `summarise.py` | Byte-identical `results.json`. `results_md.py` gives an identical `RESULTS.md`. Scripts are identical to the repo copies |
| `verify_numbers.py` **inside the clean unzip** | **1 FAIL** (see m1) |
| 1D PINN, Pe 50, seed 0 (`pinn1d.py fwd`) | **Bit-identical**: max error 9.913910e-06, final loss 2.871e-08. CPU 16.3 s against 17.2 s logged |
| 1D inverse PINN, seed 0, draw 0 | Bit-identical, Pe = 8.08692 |
| All FD solves (`pinn1d.py fd`) | Errors identical. CPU times within -22% to +46% of the logged ones (median +2%). Pe 50 at 5,121 nodes: 1.53 ms against 1.54 ms |
| Least-squares inverse (`invfit`) | Pe estimates identical (8.1218, 7.8761, 8.2185), 13 to 16 evaluations, about 150 µs |
| OpenFOAM cavity 32² and 64², fresh cases | Identical iterations (211, 660), CPU 0.24 s and 2.82 s (2.78 s logged), Ghia RMS and u min identical. Log for 128²: converged at 2,288 iterations, final residuals about 5e-10 |
| Cavity PINN `inv` seed 0, rerun in 470 s resumable chunks with L-BFGS raised to 10,000 | Adam phase and the first 2,157 L-BFGS evaluations **bit-identical** to `cav_inv_s0` (Re 124.4 at evaluation 2,157). The continuation is new evidence (B2) |
| `pinn_figs.py` (copy) | All 7 SVGs identical apart from clip-path IDs. `live/pinn.html` byte-identical |
| Appendix script, Pe 10 and Pe 200 | Runs. Max error 7.3e-5 (Pe 10) and 0.59 (Pe 200), as the paper says |
| PyTorch | 2.15.0+cpu present, as stated |

Every number in the text, Tables 1–3 and the figure captions traces correctly to `results.json` and run logs. I checked the placeholders through the module, the rebuilt JSON (abstract identical) and the PDF text. The problems below are about **interpretation**, two wrong statements, and the PDF, the preview and the live figure, not about transcription.

---

## Blockers

### B1. The OpenFOAM inverse error is put down to the mesh. It actually comes from the measurement noise.
- **Where:** §4.4 (`_ic_para`): "found Re = 97.7, 2.3% low; its error comes from the coarser mesh, since the readings came from the 128 × 128 solution, and can be checked by refining it." The same idea is in §5 ("with an error that a finer mesh can check") and in the inverse-concl wording.
- **Evidence (new runs, `/tmp/rt8/scripts/inv_nf.py`):**
  - The same bounded search on 64², but with **noise-free** readings from the 128² solution, gives **Re = 100.09** (10 solves, 29.6 s). The bias from using the 64² mesh is therefore about 0.1%.
  - The same search on the **data's own 128² mesh**, with the paper's **noisy** readings, gives **Re = 97.61** (7 solves, 297 s). The 64² search gave 97.66.
  - So the -2.3% is entirely the 1% noise on 25 readings, not the mesh, and refining the mesh would not change it.
- **Fix:**
  - Say the 64²/128² mismatch costs about 0.1% (noise-free check) and that the -2.3% is what the noise allows: the same search on 128² gives 97.6.
  - Delete "can be checked by refining it" and the §5 clause "with an error that a finer mesh can check".
  - If you want, add `foam128` to `results.json`. The module already has an `FC128` branch, and a noise-free 64² run fits too.
  - Note that, for this data, about 97.6 is the best any method can do. That is the right target for the PINN's 124–139.

### B2. The cavity inverse PINN was stopped while its Re estimate was still falling fast. The "inherited forward bias" explanation is not supported.
- **Where:**
  - Abstract: "it inherited its forward bias and was 24.4% to 39.2% high".
  - §4.4: "climbed past the true value and ended at Re = 124.4 to 139.2 … The likely reason is the forward error … the inverse answer inherits the bias of the forward solution, and nothing in the loss warns of it".
  - §5: "In the cavity it got a wrong one … because the parameter it learns absorbs whatever error its forward solution has".
  - Conclusion 5.
  - The Fig. 7 alt text.
  - The live figure's inverse note: "because its vortex comes out too weak, it settles on too low a viscosity".
- **Evidence:**
  - `runs/cav_inv_s*.json` `nu_hist`: all three seeds rose to Re ≈ 175–230 during Adam. Through L-BFGS they were still falling by 3–8 Re per 270-evaluation chunk when the 2,000-evaluation cap stopped them. Seed 0, for example: 190.9 → 175.2 → 160.8 → 149.5 → 142.6 → 132.4 → 129.1 → 124.4. Fig. 7(b) shows this, with the curves dropping steeply at the right edge, but the text does not say it.
  - I continued seed 0 from a bit-identical reproduction, with L-BFGS allowed up to 10,000 evaluations. Re kept falling: 110.2 → 107.9 → 106.8 → 106.4. L-BFGS then stopped at 7,280 evaluations on a line-search stall (the last chunk used only 22 evaluations, the same float32 pattern as m6).
  - Final values: **Re = 106.4 (+6.4%)**, field error against OpenFOAM 128² **4.1%** (5.7% at the cap), lowest centreline u **−0.2114** (OpenFOAM −0.2138), CPU **1,990 s**. Result: `/tmp/rt8/cav/runs/cav_invlong_s0.json`.
  - So most of the 24–39% error is under-training at the fixed budget, not a forward bias the parameter "absorbs".
  - The paper's comparative conclusion still holds. Even at 106.4 the PINN is farther from the noise-limited answer (97.6) than OpenFOAM, and it took about 77 times the CPU of the 26 s search. What is wrong is the mechanism given and the "got a wrong one, with nothing in the loss to warn of it" framing.
- **Fix:**
  - State that the estimate was still falling when the L-BFGS cap was reached.
  - Report a longer run. Rerun `inv` with `lbfgs=10000` for the three seeds; about 33 min each, resumable, so feasible.
  - Rewrite the inverse paragraph, abstract sentence, §5, Conclusion 5, the Fig. 7 alt text and the live-figure note. Suggested gist: "At the training budget used for the forward runs, the PINN's Re was still far off (124–139) and falling. Trained about 40% longer, seed 0 reached 106; the solver search reached the noise limit (97.6) in 26 s."
  - Keep "nothing in the loss warns" only if it is shown. The loss did keep falling, so a user would at least see training had not converged.

### B3. The PDF cuts off the continuity equation in Eq. (3).
- **Where:** PDF page 6. The equation box ends at "…= (1/Re)∇²v," and "∂u/∂x + ∂v/∂y = 0" is missing (`.j-eq-body` has `overflow-x:auto; overflow-y:hidden`, and print clips it). On the web it scrolls sideways; at 390 px all three display equations need scrolling (`overflowing_blocks` in `/tmp/rt8/pw.json`).
- **Fix:** split Eq. (3) into two lines with `\begin{aligned}…\end{aligned}` (momentum on line 1, continuity on line 2) or into two numbered equations, then re-print the PDF and check page 6.

---

## Majors

### M1. "Under a millisecond" and "a fraction of a millisecond" are false for Pe = 50.
- **Where:**
  - §4.1 end: "a grid fine enough to match it costs a fraction of a millisecond in one dimension".
  - §5: "In one dimension, finite differences matched its accuracy in under a millisecond".
  - Live figure, layer note: "The finite-difference solve takes well under a millisecond on every grid" (hard-coded in `pinn_figs.py` line 262).
- **Evidence:** the Pe 50 match is 5,121 nodes at 1.54 ms (Table 2, abstract and Conclusion 1 all say "about 1.5 ms"). The slowest FD solve is 1.57 ms.
- **Fix:** use "in about a millisecond or two" or "in 0.3–1.5 ms". In the live note, use "in under 2 ms on every grid".

### M2. The live figure's "Compare all" note attaches the 35× ratio to the wrong test.
- **Where:** `pinn_figs.py` line 277 gives "faster, by a factor of about 35 in the cavity inverse problem up to about 140,000 in one dimension".
- **Evidence:** min(pinn/conv) = 1,409/40.2 = 35 is the **forward cavity** against 128². The cavity inverse ratio is 1,422/25.9 = 55.
- **Fix:** take the label from the argmin row, giving "about 35 in the cavity". Or list both: "35 (cavity) to 140,000 (1D inverse)".

### M3. The GPU caveat understates the cavity gap by comparing against the most accurate mesh.
- **Where:** Limits: "could close the gap in time in the cavity (about 35 times)". §4.3: "about 35 times the CPU time of the 128 × 128 OpenFOAM run".
- **Evidence:** the 128² run is 6× more accurate than the PINN. At matched or better accuracy, OpenFOAM 32² takes 0.24 s against 1,409 s, a ratio of about **5,900**, and it is still more accurate (6.1% against 11–16%). The paper rightly uses accuracy-matched ratios in 1D (Table 2) but not in the cavity.
- **Fix:** give both ratios ("35 times the 128² run; about 6,000 times the 32² run, which was still more accurate"). Change the Limits sentence so that a GPU would not close the cavity gap at equal accuracy either.

### M4. The cavity PINN set-up has limits that are disclosed only in Table 1 and never discussed. Fix them or say plainly that results are budget-limited.
- **Where:** Table 1, §4.3, Limits.
- **Evidence:**
  - (a) The cavity PINN runs in **float32**; the 1D PINN in float64. L-BFGS in float32 stalls on line-search failure while the loss is still falling. `cav_long_s0` went 2.32e-4 → 2.15e-4 → 1.99e-4 → 1.84e-4 per 270-evaluation chunk, then a 6-evaluation chunk with no change ended it. The paper calls this "stopped after 4,596, when it could make no further progress". `invlong` stalled the same way (B2).
  - (b) All forward runs stopped at the L-BFGS cap with loss still falling about 10% per chunk; the paper does say "still falling".
  - (c) 2,500 collocation points, 10,503 weights, about 23 min, soft BCs, and the lid singularity not regularized.
  - The comparison is not a straw man: architecture, Adam then L-BFGS, resampling, the normalized residual and inputs already in [0, 1] are all competent. But the 11–16% figure is a budget-and-precision-limited number, and the text reads it as what a PINN can do ("the numbers are those of a coarse mesh at the cost of a long run").
- **Fix:**
  - Add to Limits: float32, a fixed budget of about 23 min, 2,500 points and a small network, with the cavity runs not converged.
  - Either rerun one seed in float64 with L-BFGS restarts, or reword "could make no further progress" as "L-BFGS stalled (line-search failure in single precision) while the loss was still falling".
  - The task asks for the "small network" and "CPU-only" limits to be stated; only CPU-only is.

### M5. The "niche" claim is asserted as a finding but was not tested, and the paper's own inverse tests went the other way.
- **Where:**
  - Abstract: "its niche is inverse problems with many unknowns, checked across seeds".
  - Conclusion 6: "Its niche is inverse problems with many unknowns or partly known physics".
  - Callout.
- **Evidence:** both inverse tests had one unknown, and the conventional route won both. No many-unknown case was run, and the claim cites no source.
- **Fix:** reword along the lines of "The case for a PINN, if there is one, is inverse problems with many unknowns or partly known physics, which were not tested here [@raissi, @karniadakis]". Use the same hedge in the abstract and callout.

### M6. The preview does not render as BRIEF.md requires.
- **Where:** `content/cfd/previews/journal_pinn.html`.
- **Evidence:** it links `../assets/...`. Served from the repo root as BRIEF.md requires, every CSS and JS request 404s (`/content/cfd/assets/...`), KaTeX does not load and the live figure stays `hidden`. The headless test could not click a tab. I ran every browser check on a copy placed at `/post/` with `assets` linked in.
- **Fix:** rewrite `../assets/` to `../../../assets/` as BRIEF.md says, and check the result in Chromium.

### M7. The OpenFOAM reference's own error is never stated, and the Ghia comparison runs the wrong way without comment.
- **Where:** §3.2, §4.3, Table 3.
- **Evidence (`/tmp/rt8`, same 100 × 100 metric):**
  - 32², 64², 128² give 6.14% and 2.32% against 128². The apparent order is 0.72, because the top-corner singularity dominates the norm. Richardson then puts the 128² field's own error at about **3.6%** in this norm.
  - Excluding a 0.1 radius around the top corners: 2.64% and 0.57%, order 1.87, 128² error about **0.2%**.
  - The PINN error barely changes without the corners: 10.8–16.1% (base), 8.7–15.6% (w 10). So the conclusions stand.
  - Separately, the Ghia RMS **rises** with refinement: 0.0015 (32²), 0.0019 (64²), 0.0024 (128²). The u min converges at about second order to −0.2140. This means Ghia's table carries errors of about 0.002–0.005 (up to 0.005 at y = 0.85). Readers will see the coarse mesh "beat" the fine one in Table 3 without explanation.
- **Fix:**
  - Add one sentence giving the reference's own error estimate, and say the corner region dominates the full-field norm.
  - Add one sentence saying the Ghia RMS grows with refinement because Ghia's tabulated values carry errors of that size. Ghia therefore checks to about 0.003, and OpenFOAM 128² is used as the field reference.

---

## Minors

- **m1. `verify_numbers.py` fails in the clean unzip.** The README says it "checks the paper's numbers", but without the paper module, `TEXT` is empty and the node-ratio check FAILs ("1 FAILED"). Fix: skip text-dependent checks when `P is None`, and print "paper text not present: skipped".
- **m2. Pe = 200 failure is described inexactly.** §4.1 says "a nearly flat line … give up on the boundary value". The failed profile is the straight line c = 0.4 + 0.2x in all three seeds (stored profiles). It misses **both** boundary values by 0.4 and is the least-squares compromise between residual (0.04) and BC loss (0.16), giving total 0.20. Say so.
- **m3. Fairness evidence worth adding (optional).** I tried the obvious remedies at Pe = 200 with 201 points, 3 seeds each (`/tmp/rt8/alt1d.out`):
  - Hard BCs (c = x + x(1−x)N): max error 0.10–0.16.
  - Points clustered towards x = 1, soft BCs: max error **1.0** with loss down to 4e-6 to 2e-5. The network jumps to 1 between the sparse points near x = 0.
  - Hard BCs plus clustering: max error 1.0, loss about 1e-6.
  - So the headline failure is not an artefact of the plain set-up. The clustered runs are also a sharper example than the paper's of a tiny loss with a wrong answer. Worth a sentence, since "Here, at least, the loss gave the failure away" only holds for the uniform-point run.
- **m4. Grossmann et al. wording is slightly overstated.** The paper says "although a trained network can be evaluated quickly". The source says PINNs "have not been able to outperform the finite element method" in solution time and accuracy, and were faster at evaluation only "in some experiments" (the 3D Poisson test). Suggest "although in some tests the trained network was faster to evaluate".
- **m5. References use arXiv URLs where DOIs exist.** All checked references are real and correctly cited: volume, issue, pages and DOI checked on Crossref or doi.org, including Wang–Teng–Perdikaris SISC 43(5) A3055–A3081 and Grossmann IMA J. Appl. Math. 89(1) 143–174. McGreivy & Hakim NMI 6(10) 1256–1269 and "60 of 76" (79%) match the abstract. Raissi JCP 378 686–707, Ghia JCP 48(3) 387–411 and Krishnapriyan NeurIPS 34 are also correct. But wang21, grossmann and mcgreivy link to arXiv. Use 10.1137/20M1318043, 10.1093/imamat/hxae011 and 10.1038/s42256-024-00897-5.
- **m6. "Iterations" are function evaluations.** In `pinn_cav.py` the counter `lb` sums closure calls, not L-BFGS iterations, and L-BFGS restarts every 250, discarding history. Table 1 ("L-BFGS up to about 2,000 iterations"), §4.3 ("stopped after 4,596") and the Table 3 row ("L-BFGS to 10,000 iterations", which stopped at 4,596) should say "evaluations", and "cap of 10,000 (stopped at 4,596)".
- **m7. `RESULTS.md` labels the long run wrongly.** The third cavity table is headed "PINN, wall weight 1:" again; it should read "PINN, wall weight 1, L-BFGS to 10,000 (long run):" (`results_md.py`).
- **m8. "Compare all" view in the live figure (1280 and 390 px):**
  - The canvas caption "Same equations, two ways of solving them: grids and solvers against a train…" is cut off at the right edge at both widths.
  - The chart legend overlaps ("convention■PINN").
  - The 1D inverse conventional bar is almost invisible at 10⁻⁴ s.
  - The single colour key (speed 0–1) is shown under panels that include the error map.
  - The error-map scale tops out at 0.10 while the corner errors are 0.27–0.29; say "capped at 0.10".
- **m9. Live figure: everything else passes.** At 1280 and 390 px: no console errors or warnings, no failed requests. It cycles on its own (layer → cavity → error → inverse). It keeps animating 10 s after picking "Cavity flow" and 12 s after "Compare all". Canvas text renders at an effective 11 px and SVG text at ≥ 11 px on the phone. No page overflow, no KaTeX errors, no raw TeX. Readouts match `results.json`, apart from M1 and M2.
- **m10. PDF layout:**
  - Page 4 is about 85% blank: §3 has three lines and Table 1 is pushed to page 5.
  - The "3.1 Boundary layer" heading is orphaned at the foot of page 5.
  - The appendix listing wraps inline comments (`# c'`, `# c''`) onto their own lines. Shorten the comment lines or reduce the code font.
  - No promo page, no blank last page, no raw TeX. Tables are not cut and all are full width.
- **m11. Appendix prints a PyTorch UserWarning.** `float(loss())` needs `.detach()`. Also, single-call FD timing shows 161 nodes slower than 641 (first-call overhead); add a warm-up call.
- **m12. The callout's "Use a conventional solver for any forward CFD problem" goes beyond what two small 1D/2D steady cases show.** Many-query parametric use is not addressed. Suggest "for the kind of forward problems tested here".
- **m13. Repo hygiene.** The builder modified the tracked `content/journal/figure-scripts/__pycache__/style.cpython-313.pyc` and left untracked `__pycache__` folders (`agentic/`, `ops/`, `proc/`, `figure-scripts/`). Do not commit them.

## Items checked and found correct
- **Division and topics** match how Issues 25 and 28 are set on main (V5.119): "Division of Artificial Intelligence and Machine Learning", `TOPIC` = ["artificial-intelligence", "process-engineering"], and listed in the finder's `cfd` path like Issues 25 and 28.
- **Links:** all 7 `/post/` links return 200 on www.chmltech.com (a made-up slug returns 404). Their cited titles match the posts' JSON titles. Issue 27's −0.2140 and Issue 31's cavity check exist.
- **Fairness of the 1D comparison:**
  - FD is timed on one core with `process_time`, after a warm-up call and averaged over repeats. It is matched to the PINN's **median** max error with linear interpolation between nodes, which favours the PINN (node errors 3–20× smaller, as stated).
  - "13,000" (13,220) and "tens of thousands" (55,339 and 63,592) are computed correctly from the stated basis. Note the PINN time is a fixed training budget, not time to accuracy; the ratio is robust to that by orders of magnitude.
  - The PINN set-up is competent: normalized residual, float64, Adam then L-BFGS (strong Wolfe), three seeds.
- **Inverse set-up:**
  - 1D: 12 readings in [0.05, 0.95], σ = 0.01, draws seeded 1000+d, PINN Pe started at 2.
  - Cavity: 25 readings from 128², σ = 0.01, seed 7, nu started at Re 50.
  - The search uses a bounded scalar minimiser over log Re in [50, 200]. "Re 124–139" and "Re 97.7 in 9 solves, 26 s" are correct. The 128²-data / 64²-search mismatch is disclosed (but see B1 on what it causes).
- **Style:** seeds and spreads quoted throughout. Canadian spelling (centreline, neighbours, colour, -ize) with no US forms found. Author location Vancouver, BC. No "Drawn by the author". LaTeX through TEX/KaTeX. Tables and figures full column width in the PDF and on the page.

## Verdict
**FAIL.** The numbers are faithful to the runs and they reproduce, including bit-identical PINN reruns, and the main forward-problem conclusion ("does not replace a conventional solver" on these tests) is well supported. But:
- **B1:** the OpenFOAM inverse error is put down to the mesh when it is the noise (shown by noise-free and 128² reruns).
- **B2:** the cavity-inverse PINN was stopped while still converging, and the forward-bias story is not supported. Continued training reached Re 106.4 and 4.1% field error.
- **B3:** the printed Eq. (3) loses the continuity equation.
- **M1–M7:** two false "under a millisecond" statements, a wrong ratio label in the live figure, a misleading GPU and 35× framing, unstated float32 and budget limits, an untested niche claim, a broken preview, and no stated error for the OpenFOAM reference.

Fix B1–B3 and M1–M7, re-print the PDF and rerun `verify_numbers.py`. A rerun of the three cavity-inverse seeds with a higher L-BFGS cap (about 33 min each, resumable) is the cleanest way to settle B2.

Evidence files: `/tmp/rt8/` (`pw.json` and `shots/` for the browser, `alt1d.out` for the 1D remedies, `scripts/inv_nf.py` for the inverse searches, `cav/runs/cav_invlong_s0.json` for the continued cavity inverse, `pdfp*.png` for the PDF pages).

---

## Confirmation pass (2026-12-08, 18:36 UTC)

I checked every fix by rerunning it, not by reading the builder's claim. Work is in `/tmp/rt8/` (`c2/`, `uz2/`, `appx2/`, `pw2.json`, `shots2/`, `q*.png`). I edited nothing except this file, and nothing is left running.

### Blockers

| ID | Status | Evidence |
|---|---|---|
| B1 | **Fixed** | `runs/inv_cav_foam_n64_nf.json`: Re 100.088, 10 solves. `runs/inv_cav_foam_n128.json`: Re 97.593, 9 solves, 430 s. My own runs in the first pass gave 100.088 and 97.61, and the builder's 100.088 matches mine to the digit. The text now attributes the -2.3% to the noise, quotes "97.6 in nine solves and 7 min", and calls about 97.6 the noise-limited best. The two "refine the mesh" clauses are gone. New verify checks cover both searches. |
| B2 | **Fixed** | `runs/cav_invlong_s{0,1,2}.json`:<br>• Re 106.40, 111.00, 103.37.<br>• L-BFGS evaluations 7,280, 8,109, 10,221.<br>• CPU 1,659, 2,046, 2,197 s, i.e. 27.6 to 36.6 min, which the text rounds to "28 min to 37 min".<br>• Field error 4.08%, 4.45%, 3.41%, i.e. "3.4% to 4.4%".<br>**Stop reasons match the data.** Seed 2 passed the cap. Seeds 0 and 1 ended with a 22- and a 13-evaluation chunk, with the loss unchanged (1.620e-4 and 1.869e-4), which is a line-search stall.<br>**Drift.** Re fell 0.94, 1.10 and 0.50 per 1,000 evaluations over the last 1,000 evaluations, matching "0.5 to 1.1".<br>**"About 79 times".** 2,046 / 25.9 = 79, using the median seed.<br>**Reproduction.** My first-pass rerun of seed 0 was bit-identical through Adam and the first 2,157 L-BFGS evaluations, then ran the whole tail to its stop. It ended at **Re 106.40322108661829**, identical to the digit to the builder's `cav_invlong_s0.json`; only the CPU time differs (1,990 s against 1,659 s, from load). I did not rerun seeds 1 and 2: there are no checkpoints, so each would be a full run of about 30 min.<br>The inverse paragraph, abstract, §5, conclusions, Fig. 7(b) caption and alt text, and the live-figure note are all rewritten. They say the first runs were still falling at the cap and that most of the first error was under-training. |
| B3 | **Fixed** | Re-rendered PDF page 5: Eq. (3) is an `aligned` block with three lines, and continuity is present. Eqs. (1) and (2) are also split. No equation box overflows on the page at 390 px (`overflowing_blocks: []`). |

### Majors

| ID | Status | Evidence |
|---|---|---|
| M1 | **Fixed** | No "under a millisecond" or "fraction of a millisecond" is left in the text. It now reads "a millisecond or two" (§4.1) and "0.3 to 1.5 ms" (§5). The live note says "under 2 ms on every grid". A new verify check confirms the Pe 50 match takes 1–2 ms. |
| M2 | **Fixed** | The "Compare all" cavity row now uses OpenFOAM 32² ("0.24 s (32²), 40 s (128²) vs 23 min"). The minimum ratio is therefore the cavity inverse, and the note reads "about 79 (the cavity inverse problem) up to about 140,000 (the 1D inverse problem)", which is correct. |
| M3 | **Fixed** | §4.3 and Limits give both ratios: about 35 times the 128² run, and about 5,900 times the 32² run (1,409 / 0.24 = 5,871), adding that the 32² run "was still more accurate". |
| M4 | **Fixed** | Limits now name the fixed budget: about 23 min, 2,500 points, 10,503 weights, soft boundary conditions, no lid smoothing, and single precision with line-search stalls. It adds that the numbers are those of a budget-limited PINN. The long run is described as "line search failed in single precision while the loss was still falling". Table 1 gives the precision for both PINNs. |
| M5 | **Fixed** | Abstract, Conclusion 6 and the callout now present the niche as suggested by the literature ([@raissi, @karniadakis]) and say it was not tested. They also state that both inverse tests favoured the conventional route. |
| M6 | **Fixed** | The preview now uses `../../../assets/` (16 links). Served from the repo root and opened in headless Chromium at 1280 and 390 px, it has no 404s, no console errors and no KaTeX errors. The live figure runs. |
| M7 | **Fixed** | `results.json` `foam_err`: full field d32 = 6.14%, d64 = 2.32%, order 0.72, 128² error 3.58%; outside the corners order 1.87, 128² error 0.21%. These are identical to my first-pass numbers. The text gives about 3.6% overall and 0.2% away from the corners. It also explains that the Ghia RMS grows with refinement because of errors in Ghia's own table, up to about 0.005. A verify check covers this. |

### Minors

| ID | Status | Notes |
|---|---|---|
| m1 | Fixed | In the clean unzip, `verify_numbers.py` prints three `SKIP … paper text not present` lines and ends ALL PASS. |
| m2 | Fixed | The text now names the straight line c ≈ 0.40 + 0.20x, with both boundary values missed by 0.4 and the 0.04 + 0.16 loss split. A verify check confirms it. |
| m3 | Fixed | `runs/r_m{1,2,3}_s*.json` are identical to my `alt1d.out`, seed by seed (errors and losses to 4 digits). The text quotes them correctly. The text also now says, correctly, that with clustered points the loss gave no warning.<br>Cosmetic: "largest errors of 1.01 to 1.01" reads oddly. Write "about 1.01". |
| m4 | Fixed | Now reads "did not outperform it … although in some tests the trained network was faster to evaluate". |
| m5 | Fixed | wang21, grossmann and mcgreivy now link to DOIs (10.1137/20M1318043, 10.1093/imamat/hxae011, 10.1038/s42256-024-00897-5). All resolved in the first pass, and Crossref metadata matches. Krishnapriyan keeps arXiv; NeurIPS papers have no DOI, so that is fine. |
| m6 | Fixed | The cavity tables and text now say "loss evaluations" and "cap 10,000 evaluations (stopped at 4,596)". The 1D "2,000 iterations" is correctly left as iterations. |
| m7 | Fixed | `RESULTS.md` labels the long run "L-BFGS cap 10,000 evaluations (long run)" and adds the invlong lines. |
| m8 | **Partly** | Legend overlap: fixed. Tiny 1D-inverse bar: fixed. Colour-key text: now explains the capped difference scale.<br>Still open: at **390 px** the "Compare all" canvas caption is still cut off at the right edge ("…against a trained ne"). It fits at 1280 px. Shorten it for narrow canvases or let it wrap. |
| m9 | Still passes | At 1280 and 390 px: no console errors, cycles on its own, keeps animating after picking a view and after "Compare all", text renders at an effective 11 px or more, no overflow. |
| m10 | Fixed | The PDF has 21 pages. No blank or near-blank page: page 12 has the cavity text and Figure 6, and page 21 ends the references. No orphaned heading, no raw TeX, no promo page. The appendix listing no longer wraps comments. |
| m11 | Fixed | Ran the appendix at Pe 10: no warning, max error 7.3e-05. Its FD timings, after a warm-up call, now rise with grid size. |
| m12 | Fixed | The callout now reads "for forward problems of the kind tested here". |
| m13 | Fixed for tracked files | The tracked `style.cpython-313.pyc` is no longer modified. Untracked `__pycache__` folders remain; do not commit them. The zip contains no `__pycache__` or `.pt` files. |

### Rebuilds
- `summarise.py` gives an identical `results.json` both in a copy of the repo folder and in a clean unzip of the 4.1 MB zip (4,108,828 bytes). The unzipped `results.json` is byte-identical to the repo's, and the scripts and `RESULTS.md` match.
- `verify_numbers.py` ends ALL PASS in the repo, and ALL PASS with 3 SKIPs in the clean unzip.

### Is the replaced verify check sound?
The coordinator asked about the check that now tests stop reasons and drift instead of "every seed stopped before the cap". Replacing the old check was right, because it would have been false: seed 2 hit the cap. The new checks are only partly sound:
- **Drift check: sound.** It requires the Re change over the last 4 recorded points to exceed 0.05 and the text to say "not fully converged".
- **Stop-reason check: weak.**
  - The stall is inferred: any run under 10,000 evaluations counts as stalled. That is not tested from the data, for example by "last chunk under 250 evaluations and loss unchanged".
  - Its text test (`"stalled" in TEXT`) is always true, because the callout says "treat a stalled boundary term…".

  The claims are true; I checked them from the histories above. But the check would not catch a later error.
- **Suggestion (minor):** test the stall from `history` and match a specific phrase such as "line search stalled".

### Anything the fixes broke?
I found nothing substantive. Two small wording points remain:
- "each took about 79 times the search's CPU time". The seeds actually took 64, 79 and 85 times. Write "64 to 85 times (median 79)" or "about 80 times on average".
- "largest errors of 1.01 to 1.01" (see m3).

### Verdict (confirmation pass)
**PASS.** B1–B3 and M1–M7 are all fixed and confirmed by rerunning or recomputing. 12 of 13 minors are fixed, and m8 is partly fixed.

Three optional cosmetic items remain, none blocking:
- the "Compare all" caption is cut off at 390 px;
- the stop-reason verify check is weak;
- two small wording points ("each … 79 times" and "1.01 to 1.01").

The issue number is still provisional (35). Set ISSUE, rebuild the JSON and re-print the PDF at integration.

---
**Integration note (2026-12-08):** Issue 35 set at integration; content unchanged.
