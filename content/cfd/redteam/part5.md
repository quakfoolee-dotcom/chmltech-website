# Red team: CFD series Part 5 (can-you-trust-cfd-checking-it-against-hand-calculations)

Reviewer: independent red team, brief V5.88, 2026-11-30. No builder files were edited. Scratch work is in /tmp/rt5 (reruns, scripts, screenshots).

## What was checked
- **Inputs vs the sizing series.** `sizing_articles.RHO, MU, CP` = 850 kg/m³, 0.60 mPa·s, 2.0 kJ/kg·K. `sizing_line_article.Q_R` = 8.0882 m³/h. `R15['id']` = 40.94 mm. EPS = 0.045 mm. `cases.py` imports all of these; none are retyped. Line number 40-P-1002 matches. The 60 mPa·s laminar oil is inside the viscosity what-if slider of the sizing Part 5 figure (`fig3d/line.html`). **Match.**
- **Article JSON reproducibility.** Calling `cfd_part5_article.part5()` in memory gives a result identical to the committed JSON. post.py cannot be rerun because the VTK files were deleted and the bend was not to be rerun. Instead, I checked every number in results.json against an independent recomputation and the logs.
- **Hand calculations, recomputed with brentq Colebrook** (/tmp/rt5/hand.py):
  - Re 98,988, f 0.022524 → 68.11 kPa/100 m. Smooth: 0.018028 → 54.52. Swamee–Jain is 0.8% above Colebrook, which supports the article's "within 1%".
  - Hagen–Poiseuille 195.51 kPa/100 m at Re 989.9.
  - τw 5.803 Pa, uτ 0.0826 m/s, ks+ 5.27. The Ks for Colebrook to match the CFD is 0.00575 mm.
  - Q·ΔP 127.4 W; ΔT 0.0334 K per 100 m; ρv²/2 1.238 kPa.
  - All agree with RESULTS.md.
- **Case setup (straight).**
  - Geometry: cyclic wedge with patches at ±2.5°, so 5° in total. checkMesh reports "Wedge front with angle 2.5 degrees". Mesh is 4 × 18 cells (68 hex + 4 prisms on the axis), with non-orthogonality 0 and Mesh OK.
  - Boundaries and driving force: noSlip wall, `meanVelocityForce` Ubar = 1.70673 m/s.
  - k-epsilon: `nutkRoughWallFunction` Ks 4.5e-5, Cs 0.5, kqR and epsilon wall functions.
  - SST: `nutLowReWallFunction`, k = 1e-12 and `omegaWallFunction` at the wall.
  - Schemes: linearUpwind for U, upwind for k/ε/ω, SIMPLEC.
  - Logs: U/k/ε residuals reach 1e-12. The p residual stays at 0.04 (straight) and 0.42 (laminar), and Uy reaches 0.7 in the laminar run. These are normalised residuals of fields that are essentially zero, and the article explains this correctly.
- **Rerun of turb_100**: pressure gradient 0.66707458, the same as the builder's to 8 digits (56.70 kPa/100 m).
- **Rerun of sst_y1, plus 10 extra SST runs** (Ubuntu OpenFOAM v1912, smooth wall, rated flow), all vs smooth Colebrook. The 80-cell y+ 1.12 run was reproduced exactly (−6.55%).

  | radial cells | first-cell y+ | kPa/100 m | vs smooth Colebrook |
  |---|---|---|---|
  | 60 / 80 / 120 / 160 | 1.12 | 50.84 / 50.95 / 51.06 / 51.11 | −6.7 / −6.5 / −6.3 / −6.2% |
  | 80 | 2.0 | 50.10 | −8.1% |
  | 80 | 0.50 | 52.84 | −3.1% |
  | 80 / 120 (builder) / 200 | 0.163 | 54.56 / 54.68 / 54.76 | +0.09 / +0.31 / +0.46% |
  | 160 | 0.08 | 55.29 | +1.4% |
  | 200 | 0.04 | 55.58 | +2.0% |

  At fixed y+, the result hardly changes with cell count. The −6.5% at y+ ≈ 1 is therefore a real y+ effect of this solver's omega wall treatment, and the article handles that outlier honestly. However, the SST result **does not settle** below y+ = 1. It keeps rising as the wall cell shrinks (−0.7% at 0.25, +0.3% at 0.17, +2.0% at 0.04). See M2.
- **The roughness function and the Cs constant.**
  - OpenFOAM's `nutkRoughWallFunction` source (openfoam.com API, v2006) has `fnRough` = ((Ks+ − 2.25)/87.75 + Cs·Ks+)^sin(0.4258(ln Ks+ − 0.811)) for 2.25 < Ks+ < 90. It is 1 + Cs·Ks+ above 90, and Ks+ = Cμ^¼√k·Ks/ν. This is the Cebeci–Bradshaw fit to Nikuradse's sand-grain data, with Cs = 0.5 for uniform sand.
  - At Ks+ = 5.27 this gives ΔU+ = 0.85. Colebrook implies ΔU+ ≈ 2.2 at the same Re: √(8/f) is 21.06 for smooth and 18.85 for 0.045 mm.
  - This matches the CFD itself. Rough k-ε (56.70) is 7.5% above smooth k-ε (52.76), while Colebrook rough is 25% above Colebrook smooth. **So the article's explanation is correct in substance.**
  - Rerun with **Cs = 1.0** (the value often recommended for non-uniform roughness): 60.12 kPa/100 m, **−11.7%** vs Colebrook, instead of −16.75%. The article does not mention Cs (m1).
- **References checked on the web.**
  - Langelandsvik, Kunkel & Smits (2008), JFM 595, 323–339 (Princeton portal). The abstract does say the transition is "much more abrupt than the Colebrook transitional roughness function suggests", that ks = 1.6 × rms, and that k_rms/D = 1/26,000. The quote is accurate. The cambridge.org abstract page was not reachable (a permission prompt timed out), so the Princeton record was used.
  - Crane 90° bend at r/d 1.5 = 14 fT: confirmed indirectly. The eng-tips curve fit of the Crane table gives 14.0 fT at r/d 1.5.
  - Crane fT 0.021 for 1½ in.: consistent with fully rough Colebrook at 0.045 mm, which gives 0.0201 rounded up as in the Crane table. The table itself was not retrieved.
  - Rennels & Hudson formula: confirmed on fluids.readthedocs (fittings): K = fα(r/d) + (0.10 + 2.4f)sin(α/2) + 6.6f(√sin(α/2) + sin(α/2))/(r/d)^(4α/π). Recomputed: 0.2643.
  - Ito via Blevins: 0.00431·α·θ·Re^−0.17·(r/D)^0.84 with α = 0.95 + 4.42(D/r)^1.96 gives 0.2274. This matches. The radius convention could not be confirmed from the original text, but α is continuous at its stated limit (r/D 9.85) only in the r/D form, which supports it. Validity is Re 2e4–4e5, r/a 2–15 (Maya HTT summary of Ito); the case is inside both ranges.
  - ASME V&V 20-2009 (R2021) exists. The Colebrook, Nikuradse/NACA TM 1292, Launder–Spalding, Menter and Ito (J. Basic Eng. 82(1)) citations are correct.
- **Bend (not rerun).**
  - Setup: O-grid, 98,000 cells, mesh OK (max aspect 44.6, skewness 2.28).
  - Boundaries: uniform fixedValue U inlet; p = 0 and inletOutlet at the outlet; rough wall function.
  - Convergence: "SIMPLE solution converged in 408 iterations". Final residuals are p 6.6e-7 and U ≤ 1e-7.
  - Mass: phi imbalance −9e-7%. The 0.41% low flow is explained correctly (a 40-gon has an area ratio of 0.99589).
  - I recomputed K from `assets/data/cfd/part5/bend.json` section pressures: K = 0.2419 (20–35 D window) and 0.2349 (15–35 D), which match. However, the local downstream gradient is not yet developed in the fit window (M3).
- **Browser** (Playwright, 1280 and 390 px). No console errors are logged, but the figure **fails silently on load** (B1). All other controls, numbers and links were checked after patching that one line in memory (route override, file not edited). The tour then advances lam → turb → bend → all and loops, the streaks animate, and figure numbers match the article. KaTeX renders 9 nodes with 0 errors. Series links use the fixed slugs.

## Findings

| ID | Severity | Location | What is wrong | Evidence | Exact fix |
|---|---|---|---|---|---|
| B1 | **blocker** | `assets/js/cfd5.js` line 360 | The figure never starts. In the data `.then`, `resize()` runs before `update()`. `resize()` calls `draw()`, then `drawStraight()` reads `CUR.prof` while `CUR` is still null, and a TypeError is thrown. The `.catch` swallows it: it writes "could not be loaded" into `#cfd5-wait`, which was already hidden. Result: blank canvas, every value cell "–", no animation and no tour. It only draws if the reader clicks a button, and even then it never animates because `requestAnimationFrame(frame)` was never reached. The builder's screenshots were taken after clicks, which hid this. | Patched `.catch` to log: `TypeError: Cannot read properties of null (reading 'prof') at drawStraight (cfd5.js:80) … at resize (61) … at cfd5.js:360`. Unpatched page: canvas hash constant for 35 s, `#cfd5-bar` width empty, `#cfd5-wait` text "The solved results could not be loaded…". Screenshot /tmp/rt5/shots/view_390.png. | Swap the order: `ST = d[0]; BD = d[1]; BD.U = ST.turb[2].U; $('cfd5-wait').hidden = true; update(); resize(); requestAnimationFrame(frame);`. Also add `if (!CUR) return;` at the top of `draw()`, and make the `.catch` un-hide `#cfd5-wait` and `console.error` the error. Verified: with the swap alone, the tour runs and the streaks animate at 1280 and 390 px with no errors. |
| M1 | major | Check 5 text, bend table, Key points, figure bend view ("13 bores") | **The bend K depends on the downstream fit window, which sits where the flow is not yet re-developed.** The local downstream friction factor is still 3–5% above developed in the 20–35 D window. Developed f is 0.0185 upstream and 0.01875 cyclic; downstream it is 0.0219 at 10–14 D, 0.0201 at 18–22 D, 0.0191 at 26–34 D, and reaches 0.0187 only at about 38 D. Extrapolating that steeper line back to the bend understates the step. Free-slope K ranges 0.219 (10–30 D) to 0.249 (25–38 D). With the developed upstream slope anchored at 30–39 D, K = **0.27**: +18 to +21% vs Ito, +1% vs Rennels & Hudson, −7% vs Crane. "3 to 7% above Ito" and "about 13 bores to settle" (5%-of-K criterion against the steep line) are therefore not robust. The downstream 40 D is too short. | /tmp/rt5 analysis of bend.json `s_D`/`p_kpa`; RESULTS.md itself gives only "±1.5% fit-window spread". | Best fix: rerun the bend with ≥ 80 D downstream and fit where the local gradient equals the developed one (or use the cyclic f slope with a far-downstream anchor). Without a rerun: report K as a range, "0.23 to 0.27 depending on how the downstream line is fitted", vs Ito "+3% to +20%". Keep "inside the spread of the published methods (0.23–0.29)", which still holds. Replace "about 13 bores to settle" with "the pressure gradient takes 30 to 40 bores to return to the straight-pipe value". |
| M2 | major | Check 3 SST paragraph; Check 1 ("SST … +0.3%"); figure Compare-all text | "only settles once the first cell is well below y+ = 1" is contradicted by reruns. SST keeps drifting below y+ 1: −0.7% (0.25), +0.3% (0.17), +1.4% (0.08), +2.0% (0.04). It also moves ±0.2% with cell count at fixed y+ 0.163. The +0.3% headline is one point on a moving curve. The −6.5% at y+ ≈ 1 is real (60–160 cells all give −6.2 to −6.7%) and is handled honestly, but it is a property of this solver's ω wall treatment (`omegaWallFunction`, viscous ω at the first cell centre), not of SST in general. | Rerun table above. | Text: "Below y+ ≈ 0.3 the result stays within about 2% of smooth Colebrook, though it still drifts slowly as the wall cell shrinks (+2% at y+ 0.04). Near y+ = 1, with OpenFOAM's ω wall condition, it is 6.5% low." In Check 1 say "within about 2%" instead of quoting +0.3% alone. Optionally add the two extra runs (y+ 0.08, 0.04) to SST_MESHES. |
| M3 | major | Check 5 text and table; Red flags list | **The bend validation is one mesh with no y+ stated**, which is exactly the article's own red flag "One mesh, no y+". The article also does not say that the bend CFD uses the rough-wall function while Ito's data are for smooth bends: at ks+ ≈ 5 the rough wall adds about 7.5% to friction in this CFD. RESULTS.md lists both weaknesses, but the article does not. Calling it "good validation for this k-epsilon setup" overclaims, especially with M1. | results.json `bend.yplus` 59.5 is not in the article text. RESULTS "Known weaknesses". | Add: "The bend was run on one mesh (98,000 cells, first-cell y+ about 60) with the rough-wall function, while Ito measured smooth bends. Without a mesh study its K carries an unquantified mesh error, so this is a consistency check rather than full validation." Change "it is good validation" to "it is consistent with the measurements, within the spread of the published methods". |
| M4 | major | Check 1 turbulent results table (7 columns) | At 1280 px the table overflows the 760 px column (scrollWidth 853). The "First-cell y+" column is hidden behind a horizontal scrollbar on desktop. | Playwright: table 1 width 760, scrollWidth 853; screenshot /tmp/rt5/shots/tab1_1280.png. | Shorten the headers: "CFD, kPa/100 m", "Colebrook, kPa/100 m", "y+". Or drop the m³/h column (flow % is enough), or relax the `nowrap` (2, 0, 16) for this table. Recheck that scrollWidth ≤ 760. |
| m1 | minor | Check 1 roughness paragraph | The explanation is correct but leaves out the setting that drives the size of the gap. OpenFOAM's Cs = 0.5 represents uniform sand grains, and Cs = 1.0 (often suggested for non-uniform roughness) gives −11.7% instead of −16.75%. | Rerun with Cs 1.0: 60.12 kPa/100 m. | Add: "The rough-wall function has a roughness constant, Cs, left here at its default of 0.5 for uniform sand grains. Raising it to 1.0, a common choice for irregular roughness, closes the gap to about 12%. The CFD's rough-wall answer is a modelling choice, not a measurement." |
| m2 | minor | Check 1, "the roughness is small compared with the thin layer of slow liquid" / "roughness this small barely matters" | ks+ ≈ 5 is about the thickness of the viscous sublayer (y+ ≈ 5), not small compared with it. Also, in the CFD the roughness does matter (+7.5% over smooth); it just matters much less than Colebrook's +25%. | ΔU+ 0.85 (Cebeci–Bradshaw, Cs 0.5) vs about 2.2 implied by Colebrook. | "In wall units the roughness is about 5, about as tall as the viscous sublayer. OpenFOAM's rough-wall function (Cebeci and Bradshaw's fit to Nikuradse's sand-grain data) adds about 7% to the friction at this height. Colebrook adds about 25%." Consider citing Cebeci & Bradshaw (1977). |
| m3 | minor | Check 1 design paragraph | The design advice to keep 69 kPa per 100 m is sound. The supporting claims are too firm. "it errs high" holds only for new, clean pipe in the transitional range. "a new, clean line could lose nearer 57 kPa" rests on one roughness model with an assumed Ks and Cs (57 to 60 kPa for Cs 0.5–1.0, lower again if real new pipe is smoother; Langelandsvik's steel pipe had ks ≈ 8 µm). | m1 rerun; Langelandsvik abstract (k_rms/D = 1/26,000). | "Colebrook with 0.045 mm is the industry convention. For new, clean pipe it probably errs high, and real pipe gets rougher with age. The CFD suggests a new line could lose less, somewhere between about 57 and 68 kPa depending on the roughness model and the actual pipe…" |
| m4 | minor | Key points ("the 17% gap came from how the two methods model roughness, not from … the turbulence model") | Smooth-wall k-ε is itself −3.2%, so about 14 of the 17 points come from roughness and about 3 from the model. | 0.8325 = 0.968 × 0.860. | "most of the 17% gap (about 14 points) came from how the two methods model roughness". |
| m5 | minor | Test case table, "Fully developed flow in a 2.5° wedge" | The wedge patches sit at ±2.5°, so the wedge is 5° in total (WEDGE is documented as the "half-angle" in cases.py). | blockMeshDict vertices at ±2.5°; checkMesh. | "a thin 5° wedge (±2.5°)", or change `I["wedge_deg"]` to 2 × WEDGE in the text. |
| m6 | minor | Check 2, Force bullet | τw = (D/4)ΔP/L is computed from the CFD's own ΔP/L. It is a definition, not an independent check (wallShearStress failed in this build). | post.py `tau_w=RHO*G*R/2`. | Either compute τw from the near-wall velocity gradient and νt in the VTK and compare, or rename the bullet "Force (used to get y+)" and drop the word "check". |
| m7 | minor | Figure 2, straight views, "Mass balance 0.00%" | For the cyclic straight cases, the bulk velocity is imposed by meanVelocityForce, so 0.00% is set, not checked. | post.py `mass_err_pct` from ubulk vs Ubar. | Label it "Mean speed (set)" or show the bend's inlet/outlet balance only. |
| m8 | minor | Check 5 ("welded long-radius elbow … the line's 60 m equivalent length was conservative") | The claim holds only if the line actually uses long-radius elbows. Also, ASME B16.9 LR elbows have a radius of 1.5 × NPS (57.2 mm), which is r/D ≈ 1.40 on the 40.94 mm bore, not 1.5. The "60 m" is typed, not imported. | `sizing_line_article.L_DIS` = 60.0. | "If the line uses long-radius elbows, each loses about a third of what the sizing article allowed for a standard elbow, so its {L_DIS} m equivalent length is conservative." |
| m9 | minor | Several | Numbers are typed into text instead of computed (brief rule): "17%" (Key points, Fig 3 aria label), "about a third", "about 30%", "60 m", "40 bores", "within 1%". | Article source lines 119, 218, 257, 273, 283. | Compute them from R/BD/H (e.g. `abs(B100['diff_pct']):.0f`, `BD['K_total']/BD['K_part5']`, `BD['K_crane']/BD['K_ito']-1`, `sizing_line_article.L_DIS`, `bend.LU_D`). |
| m10 | minor | Figure 3 caption | "the CFD sits close to the smooth curve": at 125% flow the rough CFD point is about 9% above smooth Colebrook. | Fig 3 render. | "the CFD sits much closer to the smooth curve than to Colebrook". |
| m11 | minor | Figure 1 at 390 px | The SVG has min-width 620 inside an overflow-x:auto wrapper, so on a phone boxes 4 and 5 are off-screen until the reader scrolls sideways. This is the house `svg()` behaviour and is usable, but it is the main checklist. | /tmp/rt5/shots/fig0_390.png. | Optional: a 2-row layout (3 + 2 boxes) or a vertical stack below 560 px. |

## Answers to the specific questions
- **Fluid, flow and diameter**: they match the sizing series exactly and are imported, not retyped.
- **Wedge and boundaries**: correct for fully developed axisymmetric flow (cyclic plus meanVelocityForce, noSlip, wall functions as stated). Only the wedge angle wording is off (m5).
- **Roughness reasoning**: correct in substance and quantitatively consistent with the Cebeci–Bradshaw/Nikuradse function in OpenFOAM: ΔU+ 0.85 vs about 2.2 for Colebrook at ks+ 5.3. Ks = 0.045 mm is the right input, because Moody's ε is defined as the equivalent sand-grain roughness and the two laws agree when fully rough. The difference is only in the transitional function. Missing: the Cs constant (m1); the wording about the sublayer is wrong (m2). The Langelandsvik citation and quote are accurate.
- **Design advice (keep 69 kPa)**: sound. Its justification needs softening (m3).
- **K correlations**: Ito/Blevins 0.227, Rennels & Hudson 0.264 and Crane 14 fT = 0.294 are all correct. The CFD K itself is less certain than stated (M1, M3).
- **y+ and the −6.5% SST outlier**: the outlier is reproduced and is real; the article is honest about it. The claim that the answer "settles" below y+ 1 is not (M2).
- **Energy and mass balances**: the arithmetic is correct. The energy check validly confirms the isothermal assumption. The mass check on the bend is valid; on the straight cases it is imposed (m7). The force "check" is a definition (m6).
- **Overall message**: fair and not alarming. The verification/validation framing, the red flags and the agreement table are good practice. The one overclaim is the bend "good validation" (M1, M3).

## Verdict
**FAIL**: 1 blocker (B1, the figure does not start) and 4 majors (M1–M4). B1 is a one-line fix. M2–M4 are text and layout fixes. M1 needs either a longer-downstream bend rerun or K reported as a range.

## Confirmation pass (2026-11-30)

No builder files were edited. Scratch work is in /tmp/rt5 (`cp.py`, screenshots `cp_*.png`).

**Rebuild.** Calling `cfd_part5_article.part5()` in memory gives a result identical to the committed JSON. Every number named in the findings is now computed in the source: `rough_add`, `col_add`, `short_low`, `k_ratio`, `lr_rd`, `L_DIS`, the Swamee–Jain gap, `CS1`, `BD["ld_d"]`, `BD["recovery_D"]`. No typed numbers remain for the items in m9.

**New bend run (logs).**
- Mesh: `meta.json` gives 108,000 cells, axial 60 + 36 + 120, 40 D upstream and 80 D downstream. checkMesh: Mesh OK, max non-orthogonality 35.1, aspect ratio 59.5, skewness 2.28.
- Solver: "SIMPLE solution converged in 417 iterations" in 268 s. Final residuals are p 2.6e-7 and U, k, ε ≤ 1e-7. No bounding messages.
- Mass: phi imbalance −3.4e-7%.

**K, refitted independently** from `assets/data/cfd/part5/bend.json`, with my own windows and methods:

| Downstream window (D after bend) | Free line fits | Downstream line at developed slope | Both lines at developed slope |
|---|---|---|---|
| 55–78 | 0.2604 | 0.2592 | 0.2543 |
| 50–75 | 0.2626 | 0.2594 | 0.2545 |
| 60–78 | 0.2589 | 0.2591 | 0.2543 |
| 45–70 | 0.2644 | 0.2597 | 0.2548 |
| 20–35 (old window) | 0.2368 | 0.2554 | 0.2505 |

- The local downstream gradient divided by the developed value is 1.25 at 8 D, 1.10 at 16 D, 1.03 at 24 D, 1.02 at 32 D and 1.00 from 40 D onwards. This confirms "within 1% from about 40 bores".
- The quoted 0.254–0.261 and "0.237, 9% low" are confirmed. The vs-correlation differences recompute: Ito +14.8%, Rennels & Hudson −1.3%, Crane −11.2%. The correlation spread is 29%, and K/K_part5 is 38%.
- The SST y+ 0.08 and 0.04 runs (pressure gradients 0.65046 and 0.65385) agree with my independent runs within 0.1%. The Cs = 1.0 run (0.70725, so 60.12 kPa/100 m, −11.7%) matches mine exactly.

**Cold load in headless Chromium**, no clicks, at 1280 × 900 and 390 × 900:
- `#cfd5-wait` is hidden and populated, with no console errors, page errors or failed requests.
- The tour advances on its own, turb → bend → all → lam → turb, about 9 s per view. The progress bar runs. The canvas hash changes every 2.5 s in the turb, bend and lam views; Compare all is a static chart, as intended.
- KaTeX renders 9 nodes with 0 errors. The document width equals the viewport at both widths.
- All six tables are 760/760 at 1280 px. At 390 px they scroll inside their own wrappers.
- The figure's values agree with the article: lam +0.14% and 1.997; turb 56.7 vs 68.1, −16.8%, y+ 67; bend K 0.26, Ito 0.23, +14.7%, y+ 59; Compare all including the SST y+ series with the 0.08 and 0.04 points. The bend view now says "about 40 bores" and "Single mesh, rough-wall function: a consistency check, not full validation". The straight views show "Mean speed (set)".

**Finding by finding**

| ID | Status | Evidence |
|---|---|---|
| B1 | Fixed | Starts and tours on cold load at both widths (above). |
| M1 | Fixed | Rerun with 80 D downstream. K 0.26 (0.254–0.261), fit 55–78 D; the 20–35 D lesson is in the text and in a new red-flag bullet. Independently confirmed. |
| M2 | Fixed | Text: "within about 2% below y+ ≈ 0.3 (−0.7% to +1.9%) … still drifts"; the −6.5% is attributed to OpenFOAM's ω wall condition. Table and figure include y+ 0.08 and 0.04. |
| M3 | Fixed | Check 5 states one mesh, y+ about 59, rough wall vs smooth-bend data, "consistency check … rather than full validation". The Figure 2 caption and bend view say the same. Key points rephrased. |
| M4 | Fixed | 760/760 at 1280 px. |
| m1 | Fixed | Cs paragraph with the 60.1 kPa (−11.7%) run. |
| m2 | Fixed | "about as tall as the viscous sublayer"; +7% vs +25% (computed). |
| m3 | Fixed | "probably errs high", "between about 57 and 68 kPa". |
| m4 | Fixed | "about 3 points … about 14 from roughness" in the text and Key points. |
| m5 | Fixed | "thin 5° wedge (±2.5°)". |
| m6 | Fixed | τw moved to Check 3 as "a definition, not a check". |
| m7 | Fixed | "Mean speed (set)" in the straight views; "Bend inlet vs outlet" in Compare all. |
| m8 | Fixed | Now conditional ("if the line uses long-radius elbows"), with r/D 1.4 and 38% computed and L_DIS imported. |
| m9 | Fixed | No typed numbers remain for these items (grep of the source). |
| m10 | Fixed | "much closer to the smooth curve than to Colebrook". |
| m11 | Fixed | Figure 1 stacks vertically at 390 px, with no sideways scroll. |

**New issues introduced by the edits (all minor)**

| ID | Severity | Location | What is wrong | Fix |
|---|---|---|---|---|
| n1 | minor | Figure 1, mobile stacked layout (390 px) | The box 5 subtitle "Does it match measured data for a similar case?" runs past the right edge of its box. | Wrap it to two lines or shorten it to "Does it match measured data?". |
| n2 | minor | Check 1 roughness paragraph / Sources | The text now names Cebeci and Bradshaw, but they are not in the Sources list. | Add: Cebeci, T. and Bradshaw, P. (1977). *Momentum Transfer in Boundary Layers*. Hemisphere. |
| n3 | minor | Figure 3 aria label | "Colebrook … runs about 17 percent above the four rough-wall CFD points": Colebrook is about 20% above the CFD (the CFD is 17% below Colebrook). It also gives only "0.3 percent" for SST, while the text now says within about 2%. | "the four rough-wall CFD points sit about 17 percent below the Colebrook curve"; "within about 2 percent for the wall-resolved SST model on fine meshes". |

**Verdict: PASS.** No blockers or majors remain; three new minors (n1–n3) are optional polish.
