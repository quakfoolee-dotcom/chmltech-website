# Red team: Chmltech Online Journal Vol. 106, Issue 27 — "A Flow Solver in the Browser" (lattice Boltzmann engine)

Independent review, 5 Dec 2026, branch `journal-v106-i27`, worktree `/home/claude/cw-p5`. No builder file was edited.
All reruns were done in scratch copies under `/tmp/rt27/` (`ws/`, `ws2/`, `zip/`), one Node process at a time. No processes are left running.

## What was checked and what held

- **Engine (`assets/js/cfd-lbm.js`).** The D2Q9 equilibrium, the TRT split (symmetric/antisymmetric equilibria, Λ = (τ⁺−½)(τ⁻−½)), halfway bounce-back, the Zou–He velocity inlet and pressure outlet (all three unknown populations checked against Zou & He 1997), and the momentum-exchange force (Σ 2 fᵢ eᵢ on wall links) are all correct.
  The new moving lid, `g[OPP[i]] = fs − 6 W[i] ρ EX[i] U`, has the correct sign and form: it is the Ladd/Krüger term −2wᵢρ(eᵢ·u_w)/c_s², and it puts +x momentum into the fluid.
  `opts.magic` reproduces BGK at Λ = (τ−½)².
- **Defaults leave behaviour unchanged.** `content/cfd/part1/strouhal.js 12` gives byte-identical `lift_D12_H8_Re100.json` with the current engine and with `git show HEAD:assets/js/cfd-lbm.js` (St 0.1824, Cd 1.539 both).
  A SHA-256 over 6,000 steps of force history plus the final ux/ρ fields was also identical (current = HEAD = current with explicit `magic: 0.25`) for a cylinder, a periodic-y airfoil, a square with pressure outlet and a plate.
  The paper's "bit for bit" claim is TRUE.
  Side note: the `lift_D12_H8_Re100.json` already committed in `content/cfd/part1/` differs from a fresh run with either engine. That is Part 1 provenance, not this paper.
- **Reproduction.** `summarise.py` in a scratch copy reproduces `results.json` exactly. The clean-unzipped download zip also reproduces it exactly (`python3 -I summarise.py`, then a dict compare: identical).
  The zip's engine and appendix are identical to the site copies.
  Rerunning `pois_H8_m14`, `pois_H16_m14`, `pois_H16_m316`, `pois_tau1_bgk`, `cav_Re1000_N64`, `stab_D10_Re160` and `cyl_Re40_D12_H8` reproduced every field of the shipped `out/*.json` exactly, apart from cpu time.
  The appendix gives 7.131e-3 (H 8, Λ 1/4), 4.457e-4 (H 32, Λ 1/4) and 8.9e-13 (Λ 3/16), as quoted. Paper JSON, live-figure data (`content/journal/live/lbm27.html`) and source fill are in sync.
- **Wall-location theory.** For TRT bounce-back in Poiseuille flow, H_eff² = H² + (16Λ−3)/3, so offset × H ≈ (16Λ−3)/12: slope 4/3, zero at Λ = 3/16.
  That predicts 0.0833 at Λ = 1/4 (measured 0.0840), 1.083 for BGK at τ = 1.5 (measured 1.088) and −0.247 at τ = 0.55 (measured −0.256). The fit gives slope 1.341 and zero at 0.1871.
  The appendix error at H = 8 is predicted at ≈ 7.1e-3 from the same offset (measured 7.13e-3). Section 4 is correct.
- **Numbers.** Every placeholder value checked against `results.json`/`RESULTS.md`/`out/*.json`, including:
  - Orders 1.95/1.98.
  - Ratios 67/73.
  - Cavity errors and Richardson extrapolation (p 1.5, −0.3850, GCI 4.07%).
  - Mach fit: 0.0533 per Ma², 0.16% at U = 0.1, 0.64% at U = 0.2.
  - Zero-blockage extrapolations: Cd 1.586/1.413, Lw 2.530, St 0.1635.
  - Stability counts: 14 of 31.
  - Throughput.

  St was recomputed independently: numpy Hann FFT with 64× padding gives 0.1825/0.1814/0.1729, and zero crossings 0.1824/0.1817 (H16: see M4).
  Browser speed rerun: 15.0/11.3/11.3 Mnups against the paper's 9.3/7.3/7.9. The machine was loaded differently; this is consistent with the stated "lower bound".
- **References.** All 14 DOIs resolve on Crossref to the cited authors, titles, journals, volumes and pages: Krüger 2017, BGK 1954, Qian 1992, He & Luo 1997, Ginzburg & d'Humières 2003, Zou & He 1997, Ladd 1994, Ghia 1982, Botella & Peyret 1998, Dennis & Chang 1970, Williamson 1996, Williamson 1988, Posdziech & Grundmann 2007, Celik 2008.
  Ginzburg et al. 2008 (CiCP 3(2) 427–478) is correct as cited.
  Reference values:
  - Botella & Peyret: −0.3885698 / 0.3769447 / −0.5270771. Correct.
  - Ghia Re 100 table: correct, but see m2.
  - Williamson 1988 fit at Re 100: 0.164335 → 0.1643. Correct; the paper rightly attributes it to the 1988 fit, not to Williamson 1996.
  - Dennis & Chang Re 40: Cd 1.52, L_w/D 2.35, measured from the rear stagnation point and normalised by the diameter. Confirmed in Gautier, Biau & Lamballais (2013), arXiv:1310.6641, Table 1; the paper's normalisation is right.
  - Posdziech & Grundmann Re 100 Cd 1.33: consistent with modern 2D values (1.32–1.34) and with the Part 1 red-team check. arXiv 2605.02185 could not be fetched this session (permission request timed out).
- **Method text.** Eqs. (1)–(7), the Chapman–Enskog statements, Ma = √3 u, the τ/Mach/stability trade-off, Λ = 1/4 for stability and Λ = 3/16 for exact halfway walls are all correct.
  The Limits section is honest about 2D, low Mach, uniform grid, staircase walls, no turbulence or energy equation, and "illustration, not a design tool".
  Canadian spelling: no US forms found. No "Drawn by" lines. KaTeX: 7 equations typeset, no raw TeX in the page text. No console errors on load at 1280 or 390 px. The live figure animates on load and keeps animating after each view is picked (the canvas changes over time in all four views at both widths).

## Findings

| ID | Severity | Location | What is wrong | Evidence | Exact fix |
|---|---|---|---|---|---|
| B1 | **blocker** | `assets/js/lbm27.js` (live Figure 2): `makeCyl(0.6)`, `makeChan`, `RANGE.chan`, `cmap`/`frame` | Several settings the reader can reach make the solver diverge. The NaN then makes `cmap()` throw `TypeError: Cannot read properties of undefined (reading '0')` inside `frame()`. The exception fires before `requestAnimationFrame(frame)` is called again, so **the whole figure dies**: the canvas stays blank and frozen in every view until the page is reloaded. Diverging settings: (a) **Compare all at its default** (cylinder d = 6, Re 100, τ 0.518) diverges after ~12,500 steps (208 D/u), about 40 s for a reader who picks Compare all on this server and sooner on a fast laptop; (b) Compare all after the cylinder slider is set to ≥ 150 diverges within ~1,500 steps; (c) Compare all with the cavity slider at 1,000 (N = 38) diverges at ~12,000 steps; (d) the Channel view at the top of its slider, Re 50 (H 20, inlet u = 0.25, Ma 0.43), diverges at once, and Compare all's channel (H 14) diverges from Re 30. | Node, `/tmp/rt27/stab2.js`, `chan2.js`: d6 Re100 DIVERGED at 12,500 steps; d6 Re160 at 1,500; cav N38 Re1000 at 12,000 (Re 600/800 stable 150 lid passes); chan H20 Re50 at 600 steps, H14 Re30 diverged, H20 Re40 survives with 2.5% profile error. Playwright (`/tmp/rt27/pw2.py`): set cylinder Re 160 → Compare all, then pageerror at `cmap (lbm27.js:58)`; screenshot `/tmp/rt27/shots/all_after_re160.png` is a blank canvas with the step counter frozen at 1,417, and later clicks no longer change the note. | (1) Make the loop robust: in `cmap`, return grey when `!isFinite(t)`; wrap the body of `frame()` in try/finally so `requestAnimationFrame` is always called again. (2) Detect divergence: after each `advance`, check a few `ux` values; if any is non-finite or > 0.5, call `build()` (restart) and show "restarted: unstable at this setting". (3) Keep reachable settings inside a tested stable range. Compare-all cylinder: use d = 8 or 10, or cap its Re at a tested value. Compare-all cavity: N ≥ 48 or Re ≤ 800. Channel: limit the slider to Re ≤ 20, or hold u ≤ 0.1 by setting ν = u H/Re. (4) Test every reachable (view, Re) pair for ≥ 400 flow passes before publishing. |
| M1 | major | Abstract ("close to OpenFOAM on a similar mesh"); Section 5 ("Both are second-order methods on uniform grids, and on this flow they reach similar accuracy for similar grids"); Conclusion 2 ("similar to OpenFOAM's accuracy on similar meshes") | False. The engine's u-min error is **8 to 12 times** OpenFOAM's on comparable grids: 9.90% at 64² against 1.27% at 80², and 4.05% at 128² against 0.34% at 160². Interpolating OpenFOAM at second order to 128 gives ≈ 0.5%. The engine's observed order is 1.3 and 1.2, not 2; OpenFOAM's is 2.0, 1.8, 1.9. Compressibility is not the cause: at N 64, Re 1,000, U = 0.05 gives the same u min as U = 0.1 (−0.35014 against −0.35009). Λ matters: Λ = 1/12 gives 7.3% and Λ = 3/16 8.9%, against 9.9% with 1/4. | `results.json` cavity.1000 and openfoam_part3; scratch runs `/tmp/rt27/cavmagic.js`. | Abstract: "…was 4.05% from the Botella–Peyret benchmark, several times the error of OpenFOAM on a similar mesh in CFD series Part 3 (0.34% at 160 × 160)". Section 5: replace the sentence with "On this flow the engine converged at an observed order of only 1.2–1.3 and its error was 8 to 12 times OpenFOAM's on comparable grids; halving the lid speed did not change it, so the error is spatial, not compressibility." Conclusion 2: the same. Consider reporting the Λ sensitivity. |
| M2 | major | Section 6.2/6.3, Table 2, Figure 5, Conclusion 3 | The cylinder "validation" is framed more favourably than the data allow. (a) Grid refinement moves drag and wake length **away** from the references: Cd +1.9% (Re 40) and +4.1% (Re 100), Lw +7.2%. Applying the D12→D16 change to the zero-blockage values gives Cd ≈ 1.62 (+6% on 1.522) and ≈ 1.47 (+11% on 1.33), and Lw ≈ 2.71 (+16% on 2.345). (b) Dennis & Chang is called "the reference steady solution", but it is known to read high. The modern reference is Cd 1.49 and L_w/D 2.24 (Gautier et al. 2013; most modern solutions give 1.50–1.54 and 2.22–2.30). Against it, the engine's zero-blockage values are +6.4% (Cd) and +13% (Lw). (c) Figure 5 does not show the 16-node bars the caption and alt text describe: `lbm_figs.py` looks for `cyl_Re*_D20_H8`, but the runs are `D16`. The alt text's "the extrapolated bars sit closest to the lines" is false for L/D (2.53 against 2.345; the B = 1/16 bar at 2.30 is closer). | `out/cyl_*.json`; `lbm_figs.py` lines 179 and 196; `/tmp/rt27/shots/c13.png`; arXiv:1310.6641 Table 1. | Section 6.2: add "Refining the cylinder increased both quantities, moving them further from the reference, so the agreement after extrapolation is partly fortuitous; modern solutions give Cd ≈ 1.49–1.54 and L_w/D ≈ 2.24–2.30 [cite Gautier et al. 2013 or Taira & Colonius 2007]." Change "the reference steady solution" to "a classic steady solution". Make the same point in 6.3 and Conclusion 3. Fix `lbm_figs.py` to use `D16` and rebuild Figure 5; correct the alt text. |
| M3 | major | Section 7.2 Stability, Figure 6(b), Conclusion 4, Section 3 ("stayed stable over 40 flow passes … with margin") | The stability map runs for only 40 D/u, which is 2 domain flow-throughs. That is too short: **D = 6, Re 100 is marked "stable" but diverges at 208 passes**, and it is the live figure's Compare-all case (B1). "The slider's upper limit of 160 sits inside the stable range with margin" is unsupported: there is no run between 160 and 200, and the live figure runs indefinitely. (D = 10, Re 160 did stay stable for 400 passes in my run, so the main claim survives.) Also, τ alone does not separate stable from unstable: D 8/Re 150 is stable at τ 0.516 while D 16/Re 300 diverged at τ 0.516, so "all at the smallest relaxation times" is loose. | `/tmp/rt27/stab2.js cyl`: d10 Re160 stable 400 passes; d10 Re100 stable 400; d6 Re100 diverged at 208 passes. | Rerun the map for ≥ 400 passes (cheap: the 31 runs total minutes) and redraw Figure 6(b). Replace "with margin" with the tested facts. State that the map is for the B = 1/8 set-up and the stated duration. Add that the Compare-all grid is d = 6 once B1 is fixed. |
| M4 | major | Section 6.3 / Table 2 (B = 1/16, Re 100 run, used in the zero-blockage St and Cd) | The 16D-wide channel at Re 100 does not reach a periodic state. A second mode at **St ≈ 0.291** grows without bound: lift amplitude 0.38 → 0.51 inside the paper's averaging window (70–150 passes), then 2.0 by 300 passes, when it dominates the spectrum. This is consistent with the lowest transverse acoustic mode between the free-slip walls: c_s/(2·192) → St ≈ 0.30. Zero crossings in the window give St 0.1866 against 0.1729 from the spectral peak, and the crossing intervals vary 100–127 samples. The window's Cd (1.476) and spectral St (0.172–0.173) are barely affected, but the run is not a converged periodic solution and the paper does not say so. B1's d = 6 divergence after ~200 passes is probably the same mechanism. | `/tmp/rt27/cyl16.js 16 300`: 25-pass windows give ClAmp 0.377, 0.388, 0.441, 0.506, 0.589, 0.688, 0.871, 1.19, 1.54, 2.03; St 0.172 → 0.291 from 175 passes; Cd 1.476 → 1.468. | Say so in Section 6.3: the wide channel develops a growing transverse acoustic mode; the values come from the window before it dominates (state the window) and drag changed by < 0.1% over it. Or damp it (a sponge strip along the side walls, or a non-reflecting inlet) and rerun. Mention it under Stability. |
| M5 | major | Figures 3(a) and 4(c) (SVG on web and in PDF) | Log-axis tick labels print as raw matplotlib mathtext: "$\mathdefault{10^{-3}}$", "$\mathdefault{10^{1}}$" and so on. In 4(c) the x-ticks "64 80 96 128 160" run together as "64 8096 128160". Legends overlap data lines in 3(a) (over the Λ = 3/16 line) and in 4(a), 4(b) and 4(c). | `grep -c mathdefault`: fig3 3, fig4 2; `/tmp/rt27/shots/c8.png`, `c10.png`. | In `lbm_figs.py` set a plain formatter on log axes, e.g. `ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_: f"10$^{{{int(np.log10(v))}}}$"))` with mathtext enabled, or plain "0.001" text. Thin or rotate the 4(c) x-ticks (show 20, 40, 64, 128, 160). Move legends to empty corners (`loc="upper right"`, `framealpha=1`). Rebuild the SVGs and PDF. |
| M6 | major | PDF, Table 2 (page 12) | The table is cut off at the right edge: the "St, Re 100" column is truncated ("St, Re 1…", "0.1643 (Willian…"). | `/tmp/rt27/shots/c12.png`. | Shorten headers ("C_d Re 40", "L_w/D Re 40", "C_d Re 100", "St Re 100") and drop the "Cylinder D (nodes)" column into the Case label, or set a smaller table font in the PDF. Then re-render the PDF. |
| m1 | minor | Section 5 ("The extrapolated value carries the scheme's compressibility error … Section 7 measures it") | Wrong attribution. Section 7 measures 0.16% at Re 100, and halving U at N 64, Re 1,000 changes u min by 0.01%. The +0.93% residual is extrapolation outside the asymptotic range (orders 1.3/1.2, GCI 4.1% covers the benchmark). | `cavmagic.js` U = 0.05 run. | "The residual is within the GCI; the observed orders (1.2–1.3) show the grids are not yet in the asymptotic range." |
| m2 | minor | Section 5 Re 100; live card "u min at Re 100, 128 × 128: +0.18% from Ghia" | Ghia's −0.21090 is the tabulated node value at y = 0.4531, not the extremum. The continuous minimum is ≈ −0.214 (high-accuracy solutions, e.g. 0.2146 in arXiv:1706.03203). Comparing a parabola-fitted extremum with Ghia's node value flatters the 128² result. The engine's own three grids converge at p ≈ 1.3 towards ≈ −0.2130. | `out/cav_Re100_*`: −0.19845, −0.20701, −0.21053. | Say "Ghia's tabulated minimum is a grid-node value; the engine's own sequence extrapolates to −0.213 against about −0.214 from high-accuracy solutions." Use the placeholder `<<ghia_umin>>` instead of typing −0.21090. |
| m3 | minor | `summarise.py` tau sweep; Figure 3 caption; Section 4.2 | The τ = 1.0 runs are silently dropped: the code builds `pois_tau1.0_*`, but the files are `pois_tau1_*`. The sweep lists 4 τ values, the fit uses 14 points instead of 16, and the caption's "five relaxation times" is wrong. | `results.json` tau_sweep has 4 entries per family; `fit_n` = 14. | Use `f"pois_tau{t:g}_{tag}"`; rerun `summarise.py`, the figures and the build. |
| m4 | minor | Figure 3(b) legend; 3(a) axis | The legend says "TRT, Λ = 3/16, H = 8 to 64", but the runs are H = 8–32. The x-axis of 3(a) runs to 64 with no data. | `lbm_figs.py` line 124. | "H = 8 to 32"; set xlim to 6–40. |
| m5 | minor | Sections 4.1 and 5 (convergence criteria) | Stated stopping criteria were not met in several runs. Cavity Re 1,000 N 64 and N 96 stopped at the 150-lid-pass cap with changes of 4.6e-7 and 4.1e-7 per 500 steps (criterion 5e-8). Channel runs such as `pois_H16_m14` (change 4e-6) and `pois_H8_m316` stopped at the 40 H²/ν cap, not at "profile stopped changing" (1e-9). The effect on the results is negligible. | `change_last` in `results.json`; rerun outputs. | "…or for at most 150 lid passes (40 H²/ν), by which point the extremes changed by less than 10⁻⁶." |
| m6 | minor | Section 6.1 | "averaged over the second half of each run or longer": the Re 40 runs average the last quarter (90–120 passes). | `cases.js` `tEnd: 120, tAvg: 90`. | "averaged over the last 30 passes (Re 40) and the last 80 passes (Re 100)". |
| m7 | minor | Section 7.2 | The criterion is described as "any velocity larger than 0.6 or not a number". The code checks \|ux\|+\|uy\| on every 7th node only. | `cases.js` `stable()`. | Describe it as coded, or check every node with the vector magnitude. |
| m8 | minor | Table 3, "Compare all view" row | The live figure gives each of the three Compare-all solvers one third of the 9 ms budget (`share = budget/3`). The view therefore runs about 4–5 steps per frame per case, not 14, and not 14 D/s. | `lbm27.js` `advance()`. | Change the row to the cylinder at a 3 ms share, or label it "one case at the full 9 ms budget". |
| m9 | minor | `README.md` in model folder and zip | "about 2 to 3 CPU-hours in total" contradicts `results.json` (40.8 CPU-min) and the paper (0.7 CPU-hours). The shipped `out/cav_*.json` lack the `precision`/`minT` keys that the shipped `cases.js` writes, so the outputs predate the final harness (numerics identical). | `summarise.py` output; key diff. | Say "about 45 CPU-minutes"; regenerate or note the outputs. |
| m10 | minor | `lbm_appendix.js` (paper appendix and download) | Comments cite the wrong equations: "collide, Eq. (3)" should be Eq. (2); "stream, Eq. (2)" should be Eq. (4); "comes back (Eq. 7)" has no equation (Eq. 7 is the viscosity). The header says "run on pressure-driven flow", but the flow is body-force driven. | File lines 2, 31, 35. | Fix the numbers and the header ("force-driven channel flow"); regenerate the zip and PDF listing. |
| m11 | minor | Figure 1(a), 1(c); Figure 5(a) | In 1(a) the "e0" label overlaps the centre node and the e1 arrow. The 1(c) alt text describes "a dashed green arrow" returning from the wall, but the figure shows a short double-headed arrow. In 5(a) the label "L = 2.08 D" is partly hidden by streamlines. | `/tmp/rt27/shots/pdf_3.png`, `c13.png`. | Offset "e0" below-left of the node; match the alt text to the drawing; give the 5(a) label a white box. |
| m12 | minor | Error sign convention (Table 1, text, live note) | Errors are (value − ref)/\|ref\|, so "+4.05%" means the speed magnitude is too *low*. This is never stated. The live note's "within +4.05%" reads oddly. | `summarise.py`. | Add to the Table 1 caption: "error = (value − reference)/\|reference\|; positive u min and v min errors mean the vortex is too weak". Live note: "within 4.1%". |
| m13 | minor | Section 5, last sentence | "The live figure's 64 × 64 cavity, at u min error 9.90%, is a faithful picture of the flow": a 10% error is not "faithful". | Table 1. | "…shows the right vortex structure, with its speeds about 10% low." |
| m14 | minor | Live channel note ("The profile settles to the exact parabola…") | Pressure-driven, compressible: at the default Re 10 the density varies by 12% and the RMS error is 0.07%; at Re 40 it is 2.5% (and Re 50 diverges, B1). | `chan2.js`. | "…settles close to the exact parabola at low Reynolds number; at the top of the range the scheme's compressibility shows." |
| m15 | minor | Live cylinder tracers | Tracers live for 160 frames and are reseeded at x = 1–4. At ~4 steps per frame they travel ≈ 64 nodes and die just past the cylinder (x = 50), so the wake never shows tracers. | `lbm27.js` `drawField`; screenshot `live_cyl_1280.png`. | Scale the age limit with `spf` (e.g. kill after 3·nx/(u·spf) frames), or seed some tracers in the wake. |
| m16 | minor | Section 6.2, recirculation length | Lw is measured from the geometric rear (cx + D/2). On the 12-node staircase with cy = ny/2 + 0.3, the bounce-back wall on the two centre rows sits 0.5 node upstream of that point, which biases Lw by about −0.04 D. | `cases.js` `cylinder()`; mask rows y0/y1 end at cx + 5. | Mention the ±0.04 D ambiguity, or measure from the last solid node + 0.5. |

## Verdict

**FAIL**: one blocker (B1, the live figure can diverge and then freeze permanently, including Compare all at its default settings) and six majors (M1 OpenFOAM-parity overclaim; M2 cylinder validation framing and a missing Figure 5 data series; M3 stability map too short; M4 non-periodic B = 1/16 run; M5 raw TeX tick labels and overlaps in Figures 3/4; M6 truncated Table 2 in the PDF).
The engine itself, including the new lid and magic-parameter options, is correct and backward-compatible bit for bit, and the channel-flow verification and wall-location analysis are sound.

---

## Confirmation pass (5 Dec 2026)

Everything below was rerun independently in scratch copies (`/tmp/rt27/c2`, `ws3`, `zip2`), with Node runs serial. Nothing in the worktree was edited apart from this appended section. No jobs are left running.

### Engine change (moving-lid corner rule)

- **Defaults unchanged.** With `lid` unset the engine is still byte-identical in behaviour to HEAD:
  - The SHA-256 over 6,000 steps of forces plus the final ux/ρ fields is identical for cylinder, periodic airfoil, square with pressure outlet and plate (current = HEAD = explicit `magic: 0.25`).
  - `content/cfd/part1/strouhal.js 12` writes a byte-identical lift file with the current engine and the HEAD engine.
- **Corner rule.** The diagonal link from a top corner node into the corner, e.g. (1, N) along (−1, +1), meets the boundary at its midpoint (½, N+½). That point is exactly the corner, where the lid velocity jumps from U to 0, so its velocity is undefined in the continuum. Bouncing that link back as from a still wall is a legitimate convention.
  The code tests `solid[tx + y*nx]`, so only the two corner diagonals are affected (top-left i = 6, top-right i = 5). Every other lid link, including the other diagonal at each corner node, still gets the lid term.
  The rule is justified by its results rather than a priori:
  - Re 1,000 now converges at observed orders 2.6 and 2.7, and Richardson extrapolation lands within 0.05% of Botella & Peyret.
  - Re 100 extrapolates to −0.2140, the high-accuracy value.
  - The spurious Ma² trend of the first version is gone, which shows it came from the corners.
  The engine header and paper Section 5 describe the rule correctly. They also report the first version's errors (+9.90/+5.77/+4.05%, orders 1.3 and 1.2), which match the retained `out/cavold_*.json`.
- **Reruns.**
  - `summarise.py` reproduces `results.json` exactly (93 runs).
  - `cav_Re1000_N64` reruns to u min −0.37634 (+3.15%), v max −3.46%, v min +3.85%, all fields identical to the shipped output. `cav_Re100_N64` is also identical (−0.21335).
  - OpenFOAM comparison: interpolating Part 3 along its own order gives 1.27% × (80/64)^1.9 ≈ 1.9% at 64² and 0.34% × (160/128)^1.9 ≈ 0.52% at 128². So "1.7 times worse at 64², level at 128²" is correct.
  - Halving U at N 64, Re 1,000 changes u min by 0.12% (file `cav_Re1000_N64_U0.05`). The Re 100 lid-speed scan spans 0.019%.
- **Agreement across outputs.** `results.json`, `RESULTS.md` (every placeholder value equals the current fill, and every placeholder used is listed), the paper JSON and source, Figure 4, Table 1, the live cavity note ("3.15% too weak on this 64 × 64 grid and 0.51% on a 128 × 128 grid") and the cards all agree.

### Status of the original findings

| ID | Status | Check |
|---|---|---|
| B1 live figure divergence / freeze | **Fixed** | Settings now: channel slider Re 5–20; Compare all at fixed d 8 / Re 100, 48² / Re 400 and H 14 / Re 10. `cmap` returns grey for NaN, `frame()` uses try/catch/finally so the next frame is always requested, and `healthy()` rebuilds a solver that goes unstable. In Playwright at 1280 and 390 px: no console errors or page errors; all four views animate on load and after each click. After I forced divergence by setting ν = 10⁻⁴ on the three Compare-all solvers and then on the big cylinder, the figure restarted them (data-restarts 3, then 4), showed the restart note and kept animating. My own reruns of Compare-all d 8 / Re 100 (400 passes), cavity 48² / Re 400 and channel H 20 / Re 20 all stayed stable. But see n1. |
| M1 OpenFOAM parity overclaim | **Fixed** | The comparison now rests on correct numbers, after the engine fix (see above). |
| M2 cylinder framing, Figure 5 | **Fixed** | Text states that refinement moves drag and wake length away from the references (1.62 and 2.71 D; 1.47 at Re 100). Gautier et al. modern values are added. Figure 5 now shows the 16-node bars and a dashed Gautier line; the alt text is true. |
| M3 stability map too short | **Fixed, with one edge case** | Map rerun for 400 passes, 17 of 31 diverge; I spot-checked D 10 / Re 160 stable and D 6 / Re 100 divergent at ~200 passes. τ boundary 0.5180/0.5188 confirmed from the data. See n1 for the top slider setting beyond 400 passes. |
| M4 B = 1/16 acoustic mode | **Fixed** | Section 6.3 now describes the growth, the St ≈ 0.29 mode and c_s D/(2Wu) ≈ 0.30. This matches my run (amplitude 0.38 → 2.0, mode dominant from ~175 passes). |
| M5 raw TeX ticks, overlaps | **Fixed** | `mathdefault` appears 0 times in all six SVGs. Ticks read 10⁻⁵…10⁻³ and 10⁰/10¹. The 4(c) x-ticks are thinned and legends moved. Small residual overlaps: n5. |
| M6 PDF Table 2 truncated | **Fixed** | Table 2 fits the column (PDF p. 12, 21 pages in total). |
| m1 Richardson residual attribution | Fixed | Now "well inside the GCI … asymptotic range". True with orders 2.6/2.7 against 2.5. |
| m2 Ghia node value | Fixed | Uses `<<ghia_umin>>`. The cubic through (0.7344…0.4531) gives −0.21103; I reproduced this. |
| m3 τ = 1 runs dropped | Fixed | 16 fit points, τ list includes 1. |
| m4 Fig 3(b) legend, axis | Fixed | "H = 8 to 32", x-axis 6–40. |
| m5 convergence wording | Partly | The cap is now stated. `mach_U0.025` stopped at the 400-pass cap with a change of 3.8 × 10⁻⁶ per check, above the stated 2 × 10⁻⁶ (n3). |
| m6 averaging windows | Fixed | |
| m7 stability criterion | Fixed | `maxSpeed()` over all nodes, every 50 steps, as described. |
| m8 Table 3 Compare-all row | Fixed | Row relabelled; the caption explains the shared budget. |
| m9 README CPU time | Partly | README says "about 99 CPU-minutes"; `results.json` says 102.5 (paper: 1.7 CPU-hours). README's reference list omits Gautier et al. (n2). |
| m10 appendix comments | Fixed | Eq. (2)/(4), "force-driven". |
| m11 Figure 1/5 labels | Fixed | "e0" moved, the 5(a) label has a box. |
| m12 sign convention | Fixed | Defined in the Table 1 caption; live note reworded. |
| m13 "faithful picture" | Fixed | |
| m14 channel note | Fixed | |
| m15 tracers | Fixed | The age limit scales and half the cylinder tracers reseed in the wake region. |
| m16 Lw reference point | Fixed | Ambiguity of about 0.04 D stated. |

### Other checks

- **Section 7.1, abstract, Conclusions, Limits.**
  - No Ma² trend is claimed. Every number is supported: 0.02% across lid speeds, 0.12% at Re 1,000, 76.9% density deviation at U = 0.2 located at the corner.
  - Limits correctly say that compressibility limited the pressure-driven channel and that the lid corners need the Section 5 rule.
  - The cylinder conclusion is now appropriately hedged ("Strouhal number is the reliable result").
- **Gautier et al.**
  - C_D 1.4931 and L_w/D 2.2360 are confirmed from Table 2 of arXiv:1310.6641 (fine grid, r∞ = 40).
  - The DOI 10.1016/j.compfluid.2012.12.017 resolves on Crossref to Gautier, Biau & Lamballais, *Computers & Fluids* 75, 103–111 (2013).
  - The entry shows only confirmed details (it omits volume and pages, which is acceptable).
- **Download zip.** A clean unzip reproduces `results.json` exactly (`python3 -I summarise.py`). The engine and appendix are identical to the site copies.

### Remaining issues (all minor)

| ID | Severity | Location | What is wrong | Evidence | Fix |
|---|---|---|---|---|---|
| n1 | minor | Conclusion 4 ("every setting the live figure offers stayed stable"); Section 7.2 | The live cylinder's top setting (d 10, Re 160, τ 0.51875) is stable for 400 passes, as stated, but **diverges at ~670 passes** (67,000 steps). A fast machine at up to 40 steps per frame reaches that in about 30 s. The figure now restarts cleanly, so this is a wording issue, not a failure. Re 150 (τ 0.520) stayed stable for 1,000 passes. | `/tmp/rt27/stab2.js cyl [[10,160,1000]]`: DIVERGED at 67,000 steps; `[[10,150,1000]]`: stable 1,000 passes. | Either cap the cylinder slider at 150 (`RANGE.cyl = [20, 150, 5]`, then update the "160" mentions and τ⁺ 0.5188), or write in Conclusion 4 "…stayed stable for 400 passes; the top cylinder setting diverges after about 670, and the figure then restarts it". |
| n2 | minor | `README.md` (folder and zip) | Says "about 99 CPU-minutes"; `results.json` gives 102.5 (1.7 h in the paper). The `summarise.py` reference list omits Gautier et al. 2013. | `cpu_total_s`/60 = 102.5. | "about 100 CPU-minutes"; add Gautier et al. (2013). |
| n3 | minor | Section 5, run-length sentence | "…when they changed by less than 2 × 10⁻⁶": `mach_U0.025` ended at the 400-pass cap with 3.8 × 10⁻⁶ per check. | `out/mach_U0.025.json` `change_last`. | "less than 4 × 10⁻⁶ per check". |
| n4 | minor | Section 5; Figure 6 caption | "Table 1 and Figure 4(b), c." should be "Figure 4(b) and (c)". Figure 6(b) caption says "six Reynolds numbers", but the map has seven columns (160 only at D = 10). | Text, PDF p. 14. | Fix both. |
| n5 | minor | Figure 3(b), Figure 5(b), live restart note | The dashed Λ = 3/16 line runs through the 3(b) legend text. The "2.08" value label in 5(b) overlaps the reference lines. The restart note covers the top edge of the Compare-all cavity for 4 s. | PDF pp. 8 and 13; `/tmp/rt27/shots/v2restart_1280.png`. | Legend to lower right in 3(b); offset or inside-bar labels in 5(b). The note is acceptable as is. |

### Verdict

**PASS: ready to publish.** No blockers or majors remain; the five minor items above (n1–n5) should ideally be fixed in the same pass, with n1 first. All original blocker and major findings are fixed and confirmed by rerunning. The corner-rule change to the engine is correct, leaves default behaviour bit-identical to HEAD, and its new cavity numbers reproduce exactly.
