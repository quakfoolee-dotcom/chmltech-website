# Red team: CFD series Part 3 (the-cfd-mesh-why-the-same-problem-gives-different-answers)

Reviewer: independent red team, brief V5.88, 2026-11-30. No builder files were edited.

## What was checked
- **Case setup** (cases/*/system, constant, 0): 1 m square, lid `fixedValue (1 0 0)` on the top face, `noSlip` elsewhere, `empty` front/back, nu = 0.001 m²/s, so Re = 1000. simpleFoam laminar, `bounded Gauss linearUpwind grad(U)`, SIMPLEC (`consistent yes`), GAMG. Graded meshes: `((0.5 0.5 4)(0.5 0.5 0.25))` puts small cells at the walls (g40w) and the reverse for g40c. Growth ratio 4^(1/19) = 1.0757 matches dx_max/dx_min = 4.000. Correct.
- **Reruns** of u20, u40, u80 in a scratch copy (/tmp/rt3): iterations (606, 653, 1232), final residuals and the solved `U` fields are **byte-identical** to the builder's. All six logs end with "SIMPLE solution converged". Continuity errors are around 1e-10 to 1e-11, with no warnings or bounding messages. u160 was not rerun (as instructed). Its log and field were checked.
- **Reference values**, checked by web search against Marchi, Suero & Araki (2009) Tables 11–13 (scielo full text) and the ivan-pi transcription of Ghia Table I:
  - Botella & Peyret: u_min −0.3885698 @ 0.1717, v_max 0.3769447 @ 0.1578, v_min −0.5270771 @ 0.9092.
  - Ghia: −0.38289 @ 0.1719, 0.37095 @ 0.1563, −0.51550 @ 0.9063. The Re = 1000 u column was checked point by point (0.65928 … −0.18109).
  - All are quoted correctly. The citation details are also correct for Botella & Peyret, Ghia, Roache (1994), Celik et al. (2008) and Marchi (2009).
- **GCI and Richardson** (Celik et al. 2008, r = 2, q(p) = 0):
  - From the raw results.json values I get p = 1.7769 / 1.8648 / 2.0959, φ_ext = −0.3887242 / 0.3769904 / −0.5268412 and GCI_fine = 0.4809 / 0.5035 / 0.4992 %. These match the article.
  - The benchmark lies inside the band for all three quantities. The coarse triplet gives p = 2.07 / 2.06 / 1.62, with monotone convergence.
- **Independent extraction**, a different method: a cubic spline across x for the centreline value, then a cubic spline along the line for the extremum. It gives u_min errors of −17.69 / −4.43 / −1.25 / −0.34 % (the builder has −17.88 / −4.46 / −1.27 / −0.34). The GCI from these values gives p = 1.81 / 1.86 / 1.99, φ_ext(u_min) = −0.388655 (−0.022 % vs benchmark) and GCI = 0.45 / 0.50 / 0.53 %. The benchmark is still inside every band, so the conclusions are robust.
- **checkMesh defaults**: tested on a sheared test mesh in v1912. A 74.9° mesh is reported as "*Number of severely non-orthogonal (> 70 degrees) faces" and the run still ends "Mesh OK". Skewness 3.7 passes. The 70° and 4 limits are correct, and "flags" is the right word.
- **y+**: the definitions of y+ and u_τ are correct. Viscous sublayer y+ < 5 and log-law region y+ > 30 agree with Pope (2000).
- **Browser** (Playwright/Chromium at 1280 and 390 px, served from the repo root):
  - No console errors and no failed requests. The figure animates and tours on its own (about 7 s per mesh).
  - Every mesh button, Compare all, both chart tabs and the mesh-lines toggle work.
  - 20 KaTeX equations, none in error. No page-level horizontal overflow.
  - Every link to another part uses the fixed slugs.
  - The figure readouts (cells, iterations, u_min, error) match results.json and the article table for all six meshes. The one exception is F7.
- **Spelling**: Canadian (colour, centre, metre). No US forms found. There is no located worked example, so the Vancouver rule does not apply.

## Findings

| ID | Severity | Location | What is wrong | Evidence | Exact fix |
|---|---|---|---|---|---|
| F1 | major | Article "What it costs" para ("run time by 17.6", "power 2.1"); Fig. 2 u160 text ("cost 18 times"); Fig. 2 caption ("the ratios hold"); study table run times | The run times are wall-clock (Python `time.time()`) on a shared machine, so they include waiting for other jobs. The quoted ratio and exponent are inflated, and the caption's claim that "the ratios hold" is not true for wall-clock time. | u160 log: ExecutionTime 86.67 s, ClockTime 114 s, so about 24 % of the time was waiting. CPU ratio 80→160 = 86.67/6.29 = **13.8×**, exponent **1.89** (article: 17.6×, 2.07). My rerun of u80 took 14.8 s wall-clock against 6.48 s for the builder, but CPU time was 6.69 s against 6.29 s. CPU time reproduces; wall-clock does not. | In `run_cases.py` (or `post.py`), take `ExecutionTime` from the last line of `log.simpleFoam` as the run time. Regenerate runs.json, results.json, the article and the figure. Label the column "CPU time, 1 core (s)". The text then reads about "13.8 times" and "power 1.9", and "each iteration did four times the work and more" still holds (5.3× per iteration). |
| F2 | major | Article `t_quality()`, row "Non-orthogonality" | Wrong definition. Non-orthogonality is the angle between the line joining the two cell centres and the face **normal**, not the face. As written, a perfect mesh would read 90°, which contradicts "0° on every mesh" in the same row. | OpenFOAM primitiveMeshCheck: the angle comes from the cell-centre vector d and the face area vector S; 0° means aligned. | Replace with: "Angle between the line joining two cell centres and the normal to the face between them (0° is ideal)". |
| F3 | major | Fig. 2 chart, `convChart()` in cfd3.js: label "Extrapolated 0.3887 ± 0.0019"; chart aria-label "the extrapolated value and its uncertainty band sit on the benchmark" | The ± value is GCI_fine × \|φ1\|, an uncertainty band on the **fine-mesh** result, and the code draws it around \|f.umin\| = 0.3872. The label attaches it to the extrapolated value, which goes against Celik (2008) and against the article's own text ("the GCI band around the fine-mesh result"). The extrapolated value is not plotted at all. The band (about 4 px tall) is hidden behind the white 160 × 160 dot, so the legend swatch points at nothing visible. | cfd3.js: `top = Math.abs(f.umin) + g.gci_abs`. Screenshot d_u160.png. | Change the label to "160 × 160 with GCI band: 0.3872 ± 0.0019". Draw the band wider than the dot (or offset it to x+12) so it is visible. Plot φ_ext as a separate marker (for example a small ring at x = X(25600)+14) labelled "Extrapolated 0.3887". Update the aria-label to match. |
| F4 | major | Fig. 2 "Centreline profile" chart, legend at top right (`profChart()`) | The legend "Ghia et al. (1982)" and its line sample sit on top of Ghia markers and the profile curve near y = 0.95 to 1. The legend text is struck through by data at 1280 px and at 390 px. The brief says nothing may overlap. | Screenshots m_prof_all.png and d_prof_g40w.png (/tmp/rt3/shots). | Move the legend to the empty lower right (u > 0.3, y < 0.4). For example, set the legend y to `Y(0.32)` and `Y(0.22)` at x = `X(0.35)`. |
| F5 | minor | Article GCI table, column "Extrapolated vs benchmark" | The sign convention differs from the rest of the article. The study table uses magnitude (negative = too weak), but this column uses the signed difference. So u_min shows "−0.04%" although \|φ_ext\| 0.3887 > 0.3886 (stronger), and v_min shows "0.04%" although it is weaker. v_max shows "0.01%" with no sign at all. | results.json `err_ext_pct` = (ext − ref)/\|ref\|. | Use (\|φ_ext\| − \|ref\|)/\|ref\|, giving +0.04 / +0.01 / −0.04 %, and print explicit signs. |
| F6 | minor | Article GCI paragraph: "observed orders, 1.78 to 2.10" | Correct for the builder's extraction, but the observed order depends on how the extremum is extracted by about ±0.1. A cubic-spline extraction gives 1.81 to 1.99 and φ_ext within 0.02 %. The article does not say that the post-processing (interpolation to the centreline and the parabola fit at the peak) is part of the measured value. | /tmp/rt3/py/indep.py output above. | Add one sentence: "The peak value is read from a parabola through the three cells at the peak. Reading it with a spline instead moves p by about 0.1 and the extrapolated value by 0.02%, which does not change the conclusion." |
| F7 | minor | Study table vs Fig. 2 readout, u40 run time | The table shows 0.9 s (Python `f"{0.95:.1f}"`) and the figure shows 1.0 s (JS `toLocaleString`). | Browser readout "1.0 s" against the table "0.9". | Fixed by F1 (new values). Otherwise round in post.py once and pass the rounded value to both. |
| F8 | minor | Article: "the procedure the ASME *Journal of Fluids Engineering* requires of its authors" | Overstated. The JFE policy requires an estimate of numerical accuracy. Celik et al. (2008) is the *recommended* method, and other methods are allowed. | JFE numerical accuracy statement (asme.org JFENumAccuracy.pdf): GCI "the recommended method". | "...the procedure the ASME *Journal of Fluids Engineering* recommends to its authors". |
| F9 | minor | Article "Common mistakes": "Meshes 10% apart give differences smaller than the iteration error" | Stated as a general fact, but it depends on how far the iterations were taken. Celik gives r > 1.3 as "based on experience". | Celik et al. (2008). | "Meshes only 10% apart give differences so small that iteration and round-off error can swamp them." |
| F10 | minor | Article test-case para: "its exact answer is known" | Overclaim. Botella & Peyret's spectral solution is highly accurate, not exact. Marchi's 1024² result differs from it in the 6th to 7th figure. | Marchi 2009 Table 11: −0.3885721 vs −0.3885698. | "its answer is known to about seven significant figures". |
| F11 | minor | Article "Judging by the pictures": "differs by 4.1 points of error" | Unclear wording. | — | "the backflow error differs by 4.1 percentage points (4.5% against 0.34%)". |
| F12 | minor | Fig. 1 top labels (`fig_cells()`) | "Fill any shape; polygons need fewer cells than triangles" starts at panel 3 and runs over the Wall layers panel, but it describes panels 2 and 3 (Triangles, Polygons). | Screenshot d_staticfig0.png. | Start it at `xs[1]` and wrap it to two lines over panels 2 and 3, or put a short label over each panel. |
| F13 | minor | Fig. 1 at 390 px | The SVG has minw 600, so on a phone half the figure (Polygons, Wall layers) is off-screen until the reader scrolls sideways, with no cue. | Screenshot m_staticfig0.png. | Lay the four panels out 2 × 2 (about 420 × 520 viewBox) so the figure fits at 380 px, or add a "scroll →" hint as other posts do. |
| F14 | minor | Fig. 2 in "Compare all" mode | The readout row shows the 160 × 160 numbers (25,600 cells, 114 s, −0.34 %) with no label saying which mesh they belong to, while all six meshes are on screen. | Screenshot m_all.png. | In 'all' mode, hide the readout row or show "Finest mesh (160 × 160):" before it. |
| F15 | minor | content/articles/fig3d/cfd3.html; alt texts | The numbers are typed in, not produced by a script: initial readouts 400 / 606 / 0.3 s / 0.319 / −17.9 %, the caption "−0.3886 m/s", the Fig. 3 alt text "about 18 to 24 percent", and "16,641 points" in the table. They are correct today but break the brief's "never typed in" rule and will go stale after F1. | grep of the article JSON and fig3d html. | Generate cfd3.html from cfd_part3_article.py using results.json (or leave the readouts blank until the JS fills them). Build the alt-text numbers from E[...] and the Ghia point count from 129**2. |

## Not findings (checked and correct)
- Re = 1000 setup, BCs, schemes and SIMPLEC are as stated. The convergence claim (p < 1e-8, U < 1e-9, all six converged) is correct.
- Every number in the study table, the GCI table and the text (17.9, 4.5, 1.3, 0.34 %, Ghia −1.5 %, g40w 3.0 %, g40c 10.0 % / 17.8 %, RMS 0.0076 / 0.0059 / 0.0264, growth 7.6 %) matches results.json.
- "the benchmark sits inside the GCI band" is true for all three quantities, by both extraction methods.
- The checkMesh limits of 70° and 4 are correct.
- The y+ bands match Pope (2000). The aspect ratios of 1 and 4 are correct.
- The second-order guide in Fig. 3 has the right slope: error ∝ N⁻¹ = h².
- All source links resolve to the right papers.

## Verdict
**FAIL**: 4 majors (F1 run-time ratios inflated by machine load; F2 wrong non-orthogonality definition; F3 GCI band mislabelled as being on the extrapolated value and invisible; F4 legend overlap in the profile chart) and 11 minors. No blockers. The CFD, the reference values and the GCI arithmetic are sound. After F1 to F4 are fixed and the scripts are rerun, this should pass.

## Confirmation pass (2026-11-30)

Rebuilt with `post.py`, `cfd_part3_article.py` and `preview.py`. Checked the new article JSON, `fig3d/cfd3.html` (now generated by the article script), `assets/data/cfd/part3/*.json`, `cfd3.js` and the preview in headless Chromium at 1280 and 390 px (screenshots in /tmp/rt3/shots2).

The browser check found:
- No console errors and no failed requests.
- The figure animates and tours on its own.
- Every control works.
- 21 KaTeX equations, none in error.
- No page overflow at either width.
- Every link to another part uses the fixed slugs.

### CPU times against the logs
`ExecutionTime` on the last line of each `log.simpleFoam`, compared with `cpu_s` in study.json, the table and the readouts:
- u20 0.25, u40 0.91, u80 6.29, u160 86.67, g40w 0.79 and g40c 1.13 s. All match.
- Ratio 80 → 160: 86.67/6.29 = 13.78 (article "13.8").
- Iterations ×2.62 ("2.6") and CPU time per iteration ×5.25 ("5.3").
- Exponent ln 13.78 / ln 4 = 1.89 ("1.9").
- My rerun of u80 gives 6.69 s CPU, within 6 %, so the times reproduce.
- The GCI numbers are unchanged: p 1.78 / 1.86 / 2.10, φ_ext 0.3887 / 0.3770 / 0.5268, GCI 0.48 / 0.50 / 0.50 %.

| ID | Status | Evidence |
|---|---|---|
| F1 | fixed | CPU time is used throughout: table "CPU time, 1 core (s)", text "13.8", "5.3 times", "power 1.9", figure "87 s … 13.8 times the CPU time", and a caption that states CPU time. |
| F2 | fixed | "…and the normal to the face between them (0° is ideal)". |
| F3 | fixed | Legend "160 × 160 with GCI band: 0.3872 ± 0.0019". The band is drawn offset and is visible. A separate ring marks "Extrapolated (Richardson): 0.3887". The aria-label is corrected. |
| F4 | fixed | The profile legend has moved to the empty lower right and does not overlap anything at 1280 or 390 px. |
| F5 | fixed | Magnitude convention: +0.04 / +0.01 / −0.04 %, with a "(size)" header. |
| F6 | fixed | The sentence on reading the peak is added and traced in RESULTS.md. |
| F7 | fixed | Rounded once (`cpu_txt`). The table and the figure both show 0.91 s for u40. |
| F8 | fixed | "recommends to its authors". |
| F9 | fixed | "…iteration and round-off error can swamp them. Celik and co-authors recommend a ratio above 1.3". |
| F10 | fixed | "known to about seven significant figures… highly accurate spectral method". |
| F11 | fixed | "4.1 percentage points (4.5% against 0.34%)". |
| F12 | fixed | Each panel now has its own label; the misplaced spanning labels are gone. |
| F13 | fixed | Figure 1 is a 2 × 2 grid (viewBox 430 × 490) and fits at 342 px with no sideways scroll. |
| F14 | fixed | In Compare all, "Readouts below: the finest mesh, 160 × 160" is shown. |
| F15 | fixed | `fig3d/cfd3.html` is written by the article script from results.json. The Ghia count comes from `129 ** 2` and the alt-text numbers are computed. |

### New findings from the edits
| ID | Severity | Location | What is wrong | Fix |
|---|---|---|---|---|
| N1 | minor | Figure 2 "Answer vs cells", legend above the plot | "Benchmark 0.3886" sits directly under "Extrapolated (Richardson): 0.3887". The text boxes touch: about 1 px overlap at 390 px, 0.5 px at 1280. It is readable but cramped. | Move the benchmark label to the right end of the dashed line, below it (`y: Y(ref) + 12`, `text-anchor: end`, `x: CW - R - 4`), or start the legend 6 px higher. |
| N2 | minor | Figure 1, Wall layers panel | The dimension label now reads "First / cell". The word "height" was lost in the 2 × 2 rewrite, so the tick marks a "first cell" rather than its height. The aria-label still says "the height of the first cell marked". | Add a third line, "height", at y = 456, or shorten it to "1st cell height" on two lines. |
| N3 | minor | Figure 1 at 1280 px | The 430-wide viewBox is scaled to the 760 px column, so the figure is 760 × 866 px. It has about 115 px of empty band between the rows and very large labels. It is not wrong, but it takes a full screen for four small sketches. | Close the gap between rows (row 2 titles at y ≈ 225), or use the four-across layout above 600 px and the 2 × 2 grid below it (two SVGs swapped by CSS). |

Housekeeping note: an `http.server` on port 8761 (pid 6278, cwd the repo root) was running before this pass. I did not start it and left it alone. My own servers (8763, 8764) were stopped.

### Verdict (confirmation pass)
**PASS**: F1 to F15 are all fixed. No blockers or majors remain. N1 to N3 are minor and cosmetic, and they can be fixed at integration.
