# Red team: CFD series Part 2 (how-to-read-a-cfd-result-contours-vectors-and-streamlines)

Reviewer: independent red team, 2026-11-30. Builder files were not edited. Work files are in /tmp/rt2 (a medium-mesh rerun, check scripts, screenshots).

## What was checked

- **Case setup (`make_case.py`).** Domain 0 to 30 H, step H/2. Inlet u = 24y(0.5 − y) on 0 < y < 0.5, set at the cell centres, so the mean is 1.000 and the peak 1.5. No-slip walls and step face. Outlet p = 0 with zero-gradient U. ν = 1/800, so Re = U·H/ν = 800 with U the mean inlet velocity and H the outlet channel height. This is Gartling's definition, as reproduced in the MFIX-Exa tutorial: Re = ρūH/μ = 800, ū = 1, H = 1, outlet at x = 30.
- **Numerical setup.** `bounded Gauss linearUpwind`, SIMPLEC, residualControl U 1e-8 and p 1e-6. Meshes are 600×40 = 24,000 cells and 1200×80 = 96,000 cells, as stated.
- **Benchmark values.** Gartling (1990) Table III gives upper-wall separation (4.85, 0.50) and reattachment (10.48, 0.50). The lower-wall reattachment is 6.10. These come from the MFIX-Exa steady backward-facing step tutorial, which quotes Gartling's tables. Crossref confirms the Gartling citation: IJNMF 11(7), 953–967, doi:10.1002/fld.1650110704.
- **Medium mesh rerun.** Rerun in /tmp/rt2: 50 s wall clock, converged in 1307 iterations, the same as the log. It reproduces results.json exactly: corner 0.076, low 5.907, up_s 4.669, up_r 10.428, peak speed 1.496, Δp 0.2042.
  - Outlet profile is within 0.0074 U of Poiseuille, and v at the outlet is ≤ 2e-4. The outlet at 30 H does not affect the result.
  - Mass flux in and out agree to 0.13%.
- **Fine mesh.** Checked from the log only (not rerun). Converged in 2363 iterations with final initial residuals 2.04e-9, 9.98e-9 and 8.41e-9. This matches results.json.
  - Error percentages recomputed: −0.36, −0.25 and −0.27 (fine); −3.17, −3.73 and −0.50 (medium). Correct.
  - 12.16 step heights, up_len 5.61, 0.137 and 14% all check.
- **Exported field (`bfs.json`, 401×41 nodes).** Peak speed 1.499. Minimum u −0.203 at (4.70, −0.40); the cell value is 0.205 at (4.76, −0.41). Pressure rise 0.202 from the nodes against 0.203 in the JSON. Lowest pressure is at the step corner. Zero crossings of results.json `wall` (every 4th cell) give 6.078, 4.839 and 10.452. Figure 3's shear range (−0.0067 to 0.0192) fits its axis.
- **Browser streamlines.** I replicated the JS bilinear sampler and RK4 tracer in Python on bfs.json.
  - With "inlet only", all 24 lines run from x = −0.75 to x = 20, and none passes through a u < 0 point. The claim holds.
  - With "across the channel", all 8 lower-rake seeds below y = 0 close as loops in the lower bubble (back to within 0.015 H), the 9 seeds above leave at x = 20, and all 7 upper-rake seeds close in the upper bubble.
  - Tracers are advected by the same bilinear solved field (forward Euler, at most 0.05 s per step), so they do follow the solved field.
- **Browser, 1280 and 390 px** (Playwright, served from the repo root):
  - No console errors and no failed requests.
  - The tour advances on its own (contour to vector after 10 s).
  - All controls respond. Card numbers are 6.08, 4.84–10.45, 0.20 U and 96,000 cells, matching the article.
  - KaTeX renders: 9 formulas, none left as raw TeX.
  - Tables fill the full column width.
  - Part links use the fixed slugs.
  - No page-level horizontal overflow at 390 px.
- **References.** Crameri, Shephard & Heron 2020 (Nat. Commun. 11, 5444, doi:10.1038/s41467-020-19160-7) is correct. Borland & Taylor 2007 (IEEE CG&A 27(2) 14–17, doi:10.1109/MCG.2007.323435) is correct; Crossref lists the second author as "Taylor II, Russell M.".

## Findings

| ID | Severity | Location | What is wrong | Evidence | Exact fix |
|---|---|---|---|---|---|
| M1 | major | Article: "the finer one to within half a percent"; "why they can be compared with the benchmark to two decimal places"; Table 1; Figure 3 caption | The separation and reattachment points come from the sign of u in the wall-adjacent cell centre (first-order wall gradient, 0.5 Δy off the wall). For the thin upper-wall bubble, this offset is bigger than the error the article claims. The near-perfect up_s match (−0.25%) is partly an artefact of the extraction. | Medium rerun, same field, two extraction methods. First-cell sign: 5.907 / 4.669 / 10.428. Second-order wall gradient (quadratic through the wall and two cells): 5.934 / 4.542 / 10.537, a shift of up to 0.13 H. The zero-u line slopes about 10 H per H near the upper wall: medium rows d = 0.0125, 0.0375, 0.0625 give up_s 4.669, 4.931, 5.141. Fine-mesh node rows d = 0.025 and 0.05 give 5.04 and 5.24 against 4.838 at d = 0.00625. Extrapolating the fine mesh to the wall gives about 6.10 / 4.77 / 10.52, that is 0.0%, −1.6% and +0.4% from Gartling. Medium with the second-order method: −2.7%, −6.4%, +0.5%. | Either (a) add the second-order wall gradient (`grad()` as in /tmp/rt2/chk.py) to `post.points`, rerun `run.sh` (~8 min) and requote; or (b) keep the numbers but write: "the finer one to within about 2% (the points are read from the cells next to the wall, which places them up to about 0.07 H from the true wall value on this mesh)". Replace "to two decimal places" with "to within a few hundredths of H". Replace "coarser mesh to within 4%" with "within about 6%" if (a) changes the medium values. Add one line to RESULTS.md on the extraction uncertainty. |
| M2 | major | Article, real-units example: "water at 20 °C flowing at 4.0 cm/s through a slot 20 mm high" | U is the mean velocity in the inlet channel, which is H/2 = 10 mm high, and H = 20 mm is the downstream channel. As written, a reader puts 4.0 cm/s through a 20 mm slot. The downstream mean speed is then 2.0 cm/s, and Re based on the inlet slot is 400. U·H/ν = 0.0402 × 0.020 / 1.004e-6 = 800 is right only with the 10 mm inlet / 20 mm channel reading. | `cfd_part2_article.py`: U_EX = 800 × NU_W / H_EX with H_EX = 0.020 m; `make_case.py` inlet occupies 0 < y < 0.5 H. | "...water at 20 °C entering through a 10 mm slot at a mean 4.0 cm/s into a channel 20 mm high." Optionally set it in a Vancouver plant per BRIEF (see m6). |
| M3 | major | Figure 2, line-plot view at 390 px | The probe SVG has viewBox 640×220 drawn into a ~330 px box. Its 12-unit text renders at about 6 CSS px: axis numbers, axis titles and the "u = 0 at y = …" label are unreadable on a phone. The "Compare all" plot (viewBox 430) is borderline at about 9 px. | Screenshot /tmp/rt2/shots/w390_line.png; figure width 342 px. | In `plot()`, take W from the SVG's client width when it is under ~520 px (for example W = max(360, clientWidth × 1.1)). Or keep the viewBox and scale font sizes by 640 / clientWidth, with a minimum of 11 px. Recheck at 390 px. |
| m1 | minor | Article: "The solver stopped when the residuals had fallen below 1e-8 for both velocity components and the pressure" | The stopping criterion was U < 1e-8 and p < 1e-6. The medium mesh stopped with p at 1.09e-8, above 1e-8. | `fvSolution` residualControl { p 1e-6; U 1e-8; }; `run_m/log.simpleFoam` last p initial residual 1.0893554e-08. | "The solver stopped when the velocity residuals fell below 10⁻⁸; the pressure residual was then about 10⁻⁸ as well." |
| m2 | minor | Figure 2 static markup `fig3d/cfd2.html` card "Fastest reverse flow 0.21 U"; article 0.20 U | The no-JS / pre-load text says 0.21 while the article and the live card say 0.20. The article value is also rounded twice: 0.205 in the JSON, then f2. | `cfd2.html` line `<strong id="cfd2-r3">0.21 U</strong>`; results.json urev_max 0.205; node min 0.2034. | Set the static text to 0.20 U. Store urev_max unrounded in results.json and round once in the article. |
| m3 | minor | Figure 2, x < 0 (−0.8 to 0 H) | The inlet channel in the contour, vector and streamline views is the analytic parabola, not solved CFD. The solved domain starts at x = 0, and the caption calls the whole picture the solved field. | `cfd2.js` `samp()`: x < 0 returns inletU(y) and v = 0. | Add to the caption: "Left of x = 0 the imposed inlet profile is drawn; the solved domain starts at the step." |
| m4 | minor | Figure 2, line plot "Along the channel" | Near the lower wall, the readout reports a spurious sign change "u = 0 at x = 0.00" at the step face. u = 0 at x = 0 is counted as a crossing. | Playwright readout at y = −0.46: "2 sign changes, u = 0 at x = 0.00, 5.96 H". | In `plot()`, skip crossings where a0[1] === 0 at the first point, or start the along-channel sample at x = dx/2. |
| m5 | minor | "Colour-scale traps" | Crameri et al. and Borland & Taylor are listed in References but never cited in the text. "Reads correctly in grey and for every reader" overstates the source: Crameri et al. tie greyscale readability to an even, monotonic lightness gradient, not to every sequential scale. | Article body; Crameri et al. 2020. | Cite "(Borland and Taylor 2007; Crameri et al. 2020)" after the rainbow bullet. Change to "A perceptually uniform sequential scale (dark to light, such as the viridis scale used in Figure 2) still reads correctly in grey and for colour-blind readers." |
| m6 | minor | Real-units example | BRIEF: "Location in any worked example is Vancouver, BC." The water example has no location. | BRIEF.md | Fold into the M2 fix: "...for example, water at 20 °C in a Vancouver plant entering through a 10 mm slot...". |
| m7 | minor | Wall-shear equation and Figure 3 axis | τ_w = μ ∂u/∂y at the wall has the opposite sign on the upper wall from what Figure 3 plots. The figure plots positive values for downstream near-wall flow on both walls. The axis label defines its own sign, so this is only a consistency note. | `fig_wall()` uses ν·u_P/(Δy/2) for both walls. | Add "(sign taken so that positive means downstream on both walls)" to the Figure 3 caption. |
| m8 | minor | Figure 2, "Inlet only" streamline view | The text says the picture "suggests smooth flow everywhere", but the moving tracers still spawn inside the bubbles and reveal them. | Screenshot w1280_inlet.png. | Either spawn tracers only on the seeded lines in this mode, or add "(the tracers, scattered everywhere, still show the bubbles)" to the text. |
| m9 | minor | Figures 1 and 3 at 390 px | The SVGs have min-width 640 and 600 px and scroll sideways inside their figure. They are usable, but not full width without scrolling. | Playwright: SVG width 640 / 600 px in a 342 px figure. | Accept if this matches the other series posts. Otherwise lower minw to about 480 and check that the labels still fit. |

## Not findings (checked and correct)

- Gartling values (6.10, 4.85, 10.48), the Re definition and the inlet profile.
- Mesh sizes and iteration counts.
- Every number in results.json against the logs, the medium rerun and bfs.json.
- The 4.0 cm/s arithmetic (ν = 1.004e-6 m²/s at 20 °C).
- Inlet-seeded streamlines never enter the bubbles, and across-channel seeds close in both bubbles.
- Tracers follow the solved field.
- The tour loops on its own and resumes after 60 s idle.
- The colour bar shows "and above" when clipped.
- Stretch factors are stated correctly: Figure 1 at 2.8×, Figure 2 at 3×.
- Canadian spelling.
- No "Drawn by the author" lines.

## Verdict

**FAIL**: no blockers, 3 majors (M1 precision of the benchmark match, M2 real-units example, M3 line-plot text unreadable at 390 px), 9 minors. After the M1–M3 fixes, Part 2 should pass.

## Confirmation pass (2026-11-30, after the builder's fixes and rerun of run.sh)

**How I rechecked**
- **Logs.** The rerun logs match the first run: fine 2363 iterations, residuals 2.04e-9 / 9.98e-9 / 8.41e-9; medium 1307 iterations, 3.00e-9 / 9.93e-9 / 1.09e-8. The solver is deterministic, as expected.
- **Build.** `cfd_part2_article.py` rebuilt in memory gives output identical to the article JSON. The preview is in sync.
- **New reading of the points.** `post.wall_grad` = (9u₁ − u₂)/(3h) is the correct quadratic through u = 0 at the wall and the cell centres at h/2 and 3h/2. I checked it by hand.
- **Medium points, independent.** My own medium rerun from before (/tmp/rt2, the same case) with my own quadratic gives 5.934 / 4.542 / 10.537. The builder's medium values, 5.934 / 4.542 / 10.537, are identical.
- **Fine points, independent.**
  - My earlier extrapolation of the zero-u line to the wall, from the exported node rows and the first cell, gave about 6.10 / 4.77 / 10.51–10.52.
  - The builder's fine values are 6.092 / 4.772 / 10.508, consistent with that.
  - The zero crossings of the new `results.json` wall arrays (every 4th cell) give 6.092 / 4.773 / 10.508.
  - Errors against Gartling recomputed: −0.13 / −1.61 / +0.27% (fine) and −2.72 / −6.35 / +0.55% (medium). Step heights 12.18, so "12.2" is correct.
- **Browser.** Headless Chromium at 1280 and 390 px:
  - No console errors and no failed requests. The tour advances on its own and every control works.
  - The cards show 6.09, 4.77–10.51, 0.20 U and "velocity residuals below 10⁻⁸".
  - KaTeX renders: 9 formulas.
  - Tables and Figures 1 and 3 fill the column at both widths, with no horizontal scroll.
  - Screenshots are in /tmp/rt2/shots2.

| ID | Status | Evidence |
|---|---|---|
| M1 | Fixed | Points now come from the second-order wall shear. Article: "coarser to within about 6% and the finer to within 2%" (largest errors 6.35% and 1.61%). It says the first-cell shortcut moves the points "by up to 0.07 H" (measured 0.066). It says the match is "a few hundredths of H" at 6.09 and 10.51 (0.008 and 0.028) and "about 0.08 H" at 4.77 (0.078). "Two decimal places" and "half a percent" are gone. RESULTS.md documents the method and the uncertainty. |
| M2 | Fixed | "water at 20 °C in a Vancouver plant entering through a slot 10 mm high at a mean 4.0 cm/s, into a channel 20 mm high". Re = 0.0402 × 0.020 / 1.004e-6 = 800 with H = 20 mm, so the example is consistent. |
| M3 | Fixed | The probe-plot viewBox now adapts: 346×215 at 390 px, with axis text 14 px high on screen. "Compare all" uses 350×217 (14 px). It is readable in w390_line.png and w390_all.png. |
| m1 | Fixed | "The solver stopped when the velocity residuals fell below 1 × 10⁻⁸; the pressure residual was then about 1 × 10⁻⁸ as well." The Figure 2 caption and card were changed to match. |
| m2 | Fixed | Static card shows 0.20 U. urev_max is stored unrounded (0.20456) and rounded once. |
| m3 | Fixed | Caption: "Left of x = 0 the imposed inlet profile is drawn; the solved domain starts at the step." |
| m4 | Fixed | The along-channel probe starts at x = 0.02. At y = −0.46 it now reports "1 sign change, u = 0 at x = 5.96 H". |
| m5 | Fixed | In-text citation "(Borland and Taylor 2007; Crameri et al. 2020)". "A perceptually uniform sequential scale ... like the viridis scale in Figure 2". Reference now reads "Taylor II, R. M.". |
| m6 | Fixed | Vancouver plant in the example. |
| m7 | Fixed, judged clear enough | The Figure 3 caption states that positive means downstream on both walls and that this is the opposite sign to the equation on the upper wall. The equation in the text is used only for its zero (τ_w = 0), which does not depend on sign, so the plot does not need to match the equation. Keeping "positive = downstream" on both walls is the more readable choice. |
| m8 | Fixed | In "Inlet only" mode, tracers now spawn on the inlet streamlines (`Tracers(n, onLines)`), and none appear in the bubbles (w1280_inlet.png). The text was changed to match. |
| m9 | Fixed | Figures 1 and 3 have narrow variants under 560 px (`.cfd2-fn`), drawn at full column width (342 px) with no scroll. The labels, inlet arrows, dimension arrows and the reattachment marker are readable (w390_figure0.png, w390_figure2.png). The Figure 3 axis was widened to 0.024 to fit the new upper-wall peak (0.0223). |

**New issues from the edits**

| ID | Severity | Location | What is wrong | Fix |
|---|---|---|---|---|
| n1 | minor | Figure 3, both widths | The "6.09" label sits on the rising lower-wall curve. At 390 px, "4.77" also touches the blue curve. Both stay legible. | Move the "6.09" label left of its marker, at the same height as the "4.77" label (for example x = X(low) − 8, anchor "end", y = Y(0) − 22). Nudge "4.77" up by about 6 px. |
| n2 | minor (wording) | Article: "coarser to within about 6%" | The largest medium error is 6.35%, shown as −6.3% in Table 1. "About 6%" is acceptable but slightly generous. | Optionally say "within about 6.5%" or "within 7%". |

Nothing else broke. Part links still use the fixed slugs. There is no stale value (6.08, 4.84, 10.45, 0.21, "half a percent", "two decimal places") left anywhere in the article, figure or preview.

**Confirmation verdict: PASS.** All 12 findings are closed; two new cosmetic minors (n1, n2) remain, and neither blocks publication.
