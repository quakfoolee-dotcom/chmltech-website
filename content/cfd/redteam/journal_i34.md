# Red team: Chmltech Online Journal Vol. 106, Issue 29

**Paper:** Cavitation in a Globe Valve: CFD Against the Recovery-Factor Method
**Worktree:** /home/claude/cw-p3, branch journal-v106-p3 (uncommitted)
**Reviewed:** 2026-12-06. Scratch work is in /tmp/rt29/. No builder file was edited.

## What was rerun

| Check | Result |
|---|---|
| `summarise.py`, full mode, in a scratch copy that symlinks the solved cases (/tmp/rt29/valve) | Gives the same `results.json` as the repo, field by field (tolerance 1e-9) |
| `verify_numbers.py` | PASS |
| Clean unzip of `chmltech-valve-cavitation-cfd-model.zip` into /tmp/rt29/zip, then `python3 -I summarise.py --from-zip` | Gives the same `results.json` as the repo. `valve_appendix.py` runs and is the same file as `assets/journal/code/valve_appendix.py` |
| `orifice_c` rerun from scratch (blockMesh, simpleFoam, 2,000 iterations, 91 s) | q, Δp, p_min, corner taps and p_vc match `post.json` to 1e-8. C = 0.60621, recomputed by hand from the tap pressures |
| `trim_full_c` rerun from scratch (4,000 iterations) | Matches the monitor at 2,000 and 4,000 iterations exactly (Δp 18,193.3 Pa, p_min −6,428.1 Pa, K_v 34.904) |
| "No Iterations 0" in every `log.seg*` of all 24 cases | None found |
| ISO 5167-2 RHG C, computed independently for β = 0.5, Re 1e5, D = 52.5 mm | Corner taps 0.60889, D–D/2 taps 0.60820, loss ratio 0.7311. Uncertainty 0.5 + 0.165 = 0.665%. Paper correct |
| IEC arithmetic: F_F 0.9571; Δp_max 403/404/388 kPa; Q_max at F_L = 0.9 of 72.7 m³/h; K_v at 20.17 and 35.25; K; 1/σ_i; ratios 2.0 and 4.1; FV-104 x 0.26 and 0.51, p1_m 571, p_min 163 | All reproduced |
| Generated paragraphs (`mesh_text`, `model_text`, `tc_text*`, `inc_text`, `sizing_text`, `limits_text`, conclusions) checked number by number against `results.json` | Arithmetic is right. Problems of wording and interpretation are listed below |
| Live figure, headless Chromium at 1280 and 390 px, both on the built page `/tmp/cw-p3-scratch/post/<slug>.html` and on the preview `content/cfd/previews/journal_i29.html` | No console errors. Cycles through the views by itself. Keeps animating after a view is picked, after "Choking" and after "Compare all". Smallest text 11.0 px. No overflow. The embedded `#v29-data` JSON parses, has no `<a`/`[@`, and is byte-identical to the source |
| PDF | 20 pages, no raw TeX, no promo page, Table 3 not cut off |
| DOIs (Crossref) | All six resolve to the cited papers, with the cited volume, issue and pages |

## Blockers

None.

## Majors

**M1. The 3.5% K_v gap between the two solvers is not caused by unsteadiness. It comes from the different discretisation of the cavitating runs, and the paper's explanation is wrong.**
*Location:* Section 7 `model_text` ("The trim's steady run never settled because the eddy behind the disc is unsteady, and the transient cavitating runs follow that unsteadiness…"). Also Section 6.2, "3.5% above the steady single-phase value".
*Evidence:*
- `case.py` uses different schemes for the two kinds of run:
  - steady runs: `div(phi,k|omega) bounded Gauss limitedLinear 1` and `grad(U) cellLimited`;
  - cavitating runs: `div(phi,k|omega) Gauss upwind` and an unlimited `Gauss linear` gradient.
- I restarted `trim_full_c` from 4,000 iterations with the cavitating-run turbulence schemes (/tmp/rt29/runs/trim_full_c_upw). It ran 2,000 iterations and was settled at 5,500 and 6,000 iterations.
  - K_v = **36.13 m³/h**. The cavitating runs give 36.14 and the paper's steady value is 34.90.
  - σ_i = **1.534**, against 1.371 (+12%).
- The steady coarse run varies by only ±0.06%, so unsteadiness cannot explain 3.5%. The paper itself says so ("more than the drift and the ±0.06% variation … explain"), and then still blames unsteadiness.

*Why it matters:*
- The trim's K_v changes by 3.5% and its σ_i by 12% with the first-order versus second-order treatment of k and ω alone. That is a model uncertainty larger than the mesh uncertainty the paper reports.
- F_L comes from runs made with first-order turbulence convection. How sensitive F_L is to this choice is unknown.

*Fix:* Replace the explanation with the scheme difference, and quote the K_v and σ_i sensitivity as a model uncertainty. Best option: rerun the cavitating sweep with the steady-run schemes (bounded limitedLinear for k and ω), or at least rerun the 350 kPa point and one plateau point, so that both kinds of run use one discretisation. Otherwise, state an F_L uncertainty that includes this effect.

**M2. The trim mesh study's σ_i "15.8%" uncertainty, and the claim that "each finer mesh resolves a deeper pressure minimum", come mostly from incomplete iteration. The "mean of the last 2,000 iterations" is the wrong statistic for these runs.**
*Location:* Section 4.3 (the averaging rule), Section 7 (`mesh_text`, Table 3, Figure 6), Limits ("never fully settled").
*Evidence:*
- In `monitor.json` the "unsettled" medium and fine runs show p_min decaying monotonically, not oscillating:
  - medium: −7,083, −6,906, −6,813, −6,767 Pa (step ratio about 0.5); final residuals about 1e-6;
  - fine: −8,573, −8,244, −7,969, −7,758 Pa (step ratio about 0.77).
- The "mean of the last 2,000 iterations" is the mean of only four snapshots taken every 500 iterations. Averaging a monotonic drift moves the result away from the converged value. The fine run's window mean is −8,136 Pa; its last value is −7,758 Pa; a geometric extrapolation in iterations gives about −7,045 Pa.
- With iteration-extrapolated values, σ_i on the coarse, medium and fine meshes is about 1.369, 1.394 and 1.419. That is +1.8% and +1.8% per refinement, a Roache-type uncertainty of about 5%, not +2.4%/+5.6% and 15.8%.
- The fine-mesh value 1.482 (x = 0.67) is biased high. The settled value is nearer 1.42 (x ≈ 0.70).
- None of these runs is "unsteady" in the sense the paper uses:
  - coarse: p_min is fixed at −6,428 Pa for the last 1,500 iterations;
  - medium: decaying, as above;
  - half lift: does jump (Δp 71,075 to 70,486), so "unsettled" is fair there.

*Fix:*
- Run the fine and medium trim cases on until the stop criterion is met; the fine run needs about 1,500 to 2,000 more iterations.
- Or, as a minimum: use the last value, or an iteration-extrapolated value, for monotonically drifting runs; keep window means for genuinely oscillating runs; and say which runs are which.
- Drop "the eddy is unsteady" as the reason for the full-lift runs, and redo Table 3, Figure 6 and the 15.8%.

**M3. The orifice check does not support "comes close to ISO 5167-2" or "the remaining difference comes from the turbulence model". The approach flow is not fully developed, and the mesh-converged C lies outside the ISO uncertainty.**
*Location:* Section 5 paragraph 1, the abstract ("within −0.7%"), Conclusion 1.
*Evidence:*
- C goes 0.6062, 0.6045, 0.6036 from coarse to fine. The extrapolated value is 0.6024, **−1.07%** from RHG.
- ISO 5167-2 (5.3.3.1, the same in the 2022 edition): ±0.5% for 0.2 ≤ β ≤ 0.6, plus 0.9(0.75 − β)(2.8 − D/25.4)% = 0.165%, so ±0.665% (k = 2).
- The medium value (−0.72%) is already outside that, not "at the edge"; the fine and extrapolated values are clearly outside. The abstract quotes the medium-mesh number only.
- The inlet is 10 D upstream with a **uniform** velocity. From `orifice_m`, U_axis/U_bulk is 1.01 at −9 D, 1.06 at −5 D, 1.09 at −2 D and 1.10 at −1 D. A fully developed profile at Re 1e5 has about 1.18 to 1.22.
- ISO 5167 coefficients assume fully developed, swirl-free flow. The profile is a candidate cause of the bias that was never tested, so blaming the turbulence model alone is not shown.

*Fix:*
- Use a fully developed inlet profile (a periodic or mapped precursor, or an inlet of 40 D or more) and rerun the orifice meshes. The coarse run takes 2 minutes.
- Or state plainly that the converged C is −1.1% from RHG, outside the ±0.67% of the standard, and that the undeveloped approach profile and the turbulence model are both candidate causes.
- Quote the fine or extrapolated value in the abstract and conclusions, not the medium one.

**M4. The onset comparison ("2.0 to 4.1 times", "unconservative") compares unlike things. The cited source itself says x_Fz rises at lower travel.**
*Location:* Section 2 last paragraph, Section 6.3 (`inc_text`), abstract, Conclusion 4, Section 8.
*Evidence:*
- SAMSON W01040 (Kiesbauer, *Hydrocarbon Processing*, June 2001), p. 5: "Globe valves with a nominal size > 2 in. with relative travels of 75% normally have x_Fz values between 0.2 and 0.35".
- The same page: "the x_Fz value increases more or less as relative travel percentage decreases". Its Table 2 gives up to about 0.8 for parabolic plugs, and about 0.5 for V-port and piston-balanced plugs, below 75% of C_v.
- The paper sets the CFD values at all three lifts (0.68 quarter, 0.71 full, 0.83 half) against the 75%-travel range. `ratio_hi` = 4.1 is the **half-lift** 0.83 divided by 0.2.
- At half and quarter lift, the source's own figures overlap the CFD values.
- The geometry differs too: square-edged flat disc, no body, axisymmetric, against contoured or parabolic plugs in real bodies. Part of the gap is geometry, not method.
- The orifice, which is the case where a like-for-like measured onset exists (Tullis & Govindarajan 1973, β = 0.33 to 0.88), is not compared with measured incipient data.

*Fix:*
- Compare only the full-lift value with the 75%-travel range (0.71 against 0.2–0.35, a factor of 2.0 to 3.6), and say that real valves have higher x_Fz at lower travel.
- Add a like-for-like comparison: either the orifice's 1/σ_i (0.68) against Tullis & Govindarajan's measured incipient σ for β ≈ 0.5 (convert their downstream-referenced σ), or the IEC 60534-8-4 estimate of x_Fz from the trim's own K_v, F_L and F_d. Check the exact form in the standard; it gives about 0.3 for this trim with F_d = 0.46.
- Soften "unconservative" to what the evidence shows.

**M5. Section 8 applies the 75%-travel, larger-than-2-in. onset range to FV-104 at minimum flow, where the valve is a 1½-in. valve at about 7% of its rated C_v. The feed is not aqueous.**
*Location:* Section 8 (`sizing_text`).
*Evidence:*
- The Part 4 post gives minimum-flow C_v 1.87 against a rated C_v of 25, so the valve is near its seat.
- The SAMSON source says x_Fz rises at low travel, and its range is for sizes larger than 2 in. Smaller valves have higher x_Fz, because incipient cavitation scales with size.
- The case where the paper says "light cavitation is possible" (x = 0.51) is therefore exactly where the quoted range does not apply. Rated flow (x = 0.26) falls inside 0.2–0.35, and the paper does not mention it.
- The FV-104 data sheet gives 850 kg/m³, 0.60 mPa·s and p_c about 41 bar. That is an organic feed, not "a cold aqueous feed".
- The 163 kPa(a) mean minimum pressure uses the full-lift σ_i for a valve that is near closed. The quarter-lift σ_i, 1.46, would give about 146 kPa(a).

*Fix:*
- Say "cold liquid feed (850 kg/m³)".
- Reframe the onset discussion: at minimum flow the valve sits near its seat, where makers' x_Fz is higher. Whether FV-104 cavitates depends on its maker's x_Fz at that travel. Mention that the rated point, x = 0.26, also lies in the quoted range.
- Use the quarter-lift σ_i for the near-closed case, or say why full lift is used.

**M6. The conclusions and callout overstate what was shown about F_L.**
*Location:* Callout, Conclusions 3 and 5, abstract last sentence, Section 5 ("The two routes agree because…").
*Evidence:*
- No measured F_L exists for either restriction, as the paper admits.
- The "two independent routes" for the orifice are the same RANS model on the same coarse mesh. Both read the mean vena-contracta pressure, so they are a consistency check, not independent validation.
- The trim's F_L carries several unquantified uncertainties:
  - discretisation: K_v changes by 3.5% and σ_i by 12% with the scheme (M1);
  - mesh: only the coarse mesh was used, and its K_v is 1.9% below the fine mesh's;
  - run length: small, F_L 0.8815 from window means against 0.8824 from end values;
  - the cavitation model.
- The callout recommends "a single-phase run gives a first estimate from the vena contracta pressure" for a valve. That estimate was never made for the trim. I computed it from the section-averaged minimum pressure: 0.865 on the coarse mesh and 0.857 on the medium mesh, against 0.882 from the cavitating runs (−2% to −3%, about three times the orifice's agreement).

*Fix:*
- Call the orifice agreement a consistency check.
- Give F_L with an uncertainty band, and report the trim's single-phase estimate.
- Word the recommendation as "CFD can give a first estimate of F_L and choked flow for a special trim, to be confirmed by test". Present it as a hypothesis this study supports, not a validated capability.
- An external check is available for the orifice: the choked flow implies a discharge coefficient on (p₁ − p_v) of 0.633, about 0.625 after the approach-velocity correction. Compare that with the published contraction coefficient of sharp-edged orifices at β = 0.5 (about 0.62–0.64).

## Minors

**m1. Run length and the choked runs.**
- "0.06 s …, several times the time the water column takes to settle" (Section 4.2) is contradicted by the runs. Exponential fits to the vapour-free trim runs give τ ≈ 18–27 ms, so 0.06 s is 2 to 3 τ, and the flow was still rising 0.3–0.4%.
- The choked trim runs were still rising 0.6–1.2% over the last 0.02 s, and 1.8% at x = 0.78. The paper reports only the drift of the vapour-free runs.
- In every choked run the cavity grows at a constant rate to the end. Outflow is 1.3–2.7 times inflow (`q_out_m3h`).
- As a result, the "p₂" at the 6 D tap is not the imposed back pressure:
  - trim: 74, 48 and 33 kPa against set values of 60, 30 and 10 kPa;
  - orifice: 77 kPa against 60 kPa.
- In `cav_orifice_c_500_10` the alpha < 0.9 region reaches **8.0 D** downstream at t = 0.06 s, past the 6 D tap. The section pressure there is p_v (2,339 Pa) at 0.06 s and 49.7 kPa at 0.04 s.
- The x positions of the choked points (Fig. 4, Fig. 5 labels, "from x = 0.86 onward") are therefore transient readings.
- F_L itself is robust (above).

*Fix:* Delete "several times…". Report the plateau drift and the growing cavity. Note that x for the choked points uses transient tap pressures. Give the set p₂ in the Fig. 5 labels, or both.

**m2.** "The largest difference … at the points just below the corner, where the real flow rounds off while the IEC curve still rises" is wrong for both cases:
- Orifice: the 0.17% point (x = 0.70) lies **above** the line (q/line 1.0017).
- Trim: the 2.0% point is at x = 0.779, just **above** x_ch = 0.777, where the IEC curve is flat. That run was still rising 1.8% over the averaging window.

*Fix:* Reword, and note that the 2% point is unsettled.

**m3.** Tullis & Govindarajan (1973) found incipient and critical cavitation affected by size but **independent of pressure and velocity**; only choking is independent of all three. "Unlike its onset" (Section 5) implies onset depends on pressure level, and "nuclei in the water" (Section 6.3) is not from that paper.
*Fix:* "independent of pipe size, unlike its onset", and cite a separate source for nuclei, or drop that claim.

**m4.** The SAMSON reference:
- Author and date are known: Kiesbauer, J. (2001), *Control valves for critical applications*, Hydrocarbon Processing, June 2001; SAMSON reprint W01040 EN.
- The given URL returned HTTP 404 to a direct request on 2026-12-06. Regional mirrors (usa., singapore.samsongroup.com) return an HTML page, not the PDF. The content was confirmed from a stored copy.

*Fix:* Use the full citation and recheck or replace the link.

**m5.** The trim is a flat disc, square-edged plug compared with the IEC typical F_L for a **contoured** single-port plug (0.90 open / 0.80 close, at full rated travel; confirmed in IS/IEC 60534-2-1:1998 Table 2). Say so in the comparison sentence, not only in Limits. ISO 5167-2 has a 2022 edition; cite it, or say why 2003.

**m6.** Axisymmetry. A toroidal eddy in a 5° wedge cannot break down in 3D or precess, so the full-lift eddy-core minimum and "vapour first forms as a ring" may be artefacts of the axisymmetric model. Add this to Limits, next to the body passages. "The cavitating solver … failed on meshes with sloping cells" is a statement about this set-up, not about OpenFOAM; word it as "in our set-up".

**m7.** K and K_v include about 8 D of pipe friction between the taps. That is roughly 0.14 velocity heads: 1.5% of the trim's K and 0.5% of the orifice's. State that the coefficients are tap-to-tap values including pipe friction, as in IEC 60534-2-3.

**m8.** The BRIEF asks for residuals to be stated. The paper gives none. The coarse trim's final initial residuals are about 1e-4 (p 0.015 at the start of the last iteration, U_z 0.04); medium and fine are about 1e-6 to 1e-5. *Fix:* Add one sentence or a column to Table 2.

**m9.** Live figure:
- The "Compare all" note defines σᵢ as "the pressure drop ratio at which the lowest mean pressure reaches the vapour pressure". That is x = 1/σᵢ, not σᵢ.
- The full-lift side chart sets the medium-mesh 1/σᵢ (0.71) beside the coarse-mesh x_ch (0.78) without saying the meshes differ.
- Chart text writes "FL" without a subscript.

**m10.** Figure 3 (PDF and static SVG): the misalignment the builder noted is still there.
- Panel (b) is set higher than (a).
- (a) and (c) have different left edges.
- (c) is narrower than (d), leaving a wide gap between them.

*Fix:* Use one scale per row and align the panel boxes on a grid.

**m11.** Figure 5:
- The line artefact the builder noted is still there: a pale vertical stripe through the vapour region at the downstream face of the disc in panels 2–4, visible at 4× in /tmp/rt29/pdf/fig5zoom.png.
- The vapour renders dark brown, not the "orange" of the caption, and the blue speed field is barely visible.
- The panels are small and pixelated.
- The right-hand crop cuts off the vapour that "streams several pipe diameters down the outlet pipe".

*Fix:* Mask or interpolate across the block boundary, lighten the vapour colour map, and widen the panels.

**m12.** Figure 6: the trim's fine-mesh point (98,667 cells) has no tick label. The alt text says "a rising line for σ_i", but that panel has two lines, one falling (orifice) and one rising (trim).

**m13.** Typography and PDF:
- The Figure 3 caption mixes plain "p" with KaTeX \(p_2\).
- In Table 3, "σ_i" breaks onto its own line before ", lowest mean pressure".
- References 8–10 in the PDF print truncated URLs ending in "…".
- Page 14 ends on "At rated flow (".

**m14.** The appendix example uses K_v = 35.2 (steady, medium mesh) with F_L = 0.88 (from cavitating runs with K_v = 36.1). Its choked flow, 69.1 m³/h, is therefore 3% below the solved 71.2 m³/h for the same trim. Use one consistent pair, or say why they are mixed.

**m15.** Zip housekeeping:
- The gzipped OpenFOAM logs carry the absolute build path (`/home/claude/...`) in their headers.
- In RESULTS.md, the cavitating runs list cells as "—"; it should be the coarse-mesh counts, 14,788 and 24,036.

**m16.** The live figure meets the house rules as tested: it loops, a picked view keeps animating, tracers move over colour fields, text is at least 11 px, nothing overflows at 390 px, and there are no console errors. No change needed; listed for completeness. Canadian spelling, the Vancouver location, full-width tables, LaTeX equations and the absence of "Drawn by the author" lines are also fine.

## Verdict

**FAIL.** There are no blockers, but there are six majors (M1–M6).

The numbers reproduce exactly, from the logs through `results.json` to the text, PDF, live figure and zip. The problems are in interpretation:
- M1: the explanation of the 3.5% K_v gap is demonstrably wrong (it is the k–ω discretisation);
- M2: the trim σ_i mesh study is distorted by incomplete iteration;
- M3: the orifice "validation" sits outside the ISO uncertainty, and the approach flow is not fully developed;
- M4 and M5: the onset comparison and the FV-104 discussion apply a 75%-travel, larger-than-2-in. range where it does not hold;
- M6: the F_L conclusions are stronger than the unquantified uncertainties allow.

M1 to M3 need short reruns (orifice inlet profile; trim fine and medium iterated to convergence; ideally one or two cavitating points with matched schemes) or explicit uncertainty statements. M4 to M6 are text changes.

---

## Confirmation pass (2026-12-06)

The paper is renumbered to Vol. 106, Issue 32. It now lives in `paper_v106_i32.py`, `vlv32.*`, `chmltech-journal-vol106-issue32.pdf` and `content/cfd/previews/journal_i32.html`.

I checked every finding again by rerunning, in /tmp/rt32/. No builder file was edited. Nothing is left running.

### Reruns

| Check | Result |
|---|---|
| **M1:** matched-scheme cavitating point `cavll_trim_full_c_500_60` rerun from its `0/` fields with the repo's `run_cav.py` (1,424 CPU s) | Inlet-flow history is **bit-identical** to the builder's at all 12 times. q_in = 69.326 m³/h, p₂ tap 72.0 kPa(a), vapour 204 cm³. No skipped solves |
| **M1:** matched-scheme point `cavll_trim_full_c_500_350` rerun (930 CPU s) | Identical to the builder's `status.json`. K_v from this point is 34.88; with the 250 kPa point the mean is 34.889 m³/h. The steady coarse value is 34.917 (−0.08%) |
| **M1:** F_L by Eq. (3) from the matched sweep, recomputed by hand | Q_max 69.385 / (34.889 × 2.2361) = **0.889** |
| **M3:** `orificedev_c` rerun from scratch (developed inlet, 2,000 iterations) | C (corner taps) = **0.60664**, the same as `results.json` |
| **M3:** inlet profile of `orificedev_m` | Face list is radially monotonic. Bulk velocity / U_pipe = 1.0000; U_axis/U_bulk = 1.150 at the inlet and 1.15 at −9, −5 and −2 D (1.152 at −1 D) |
| **M2:** monitors of `trim_full_m` and `trim_full_f` | Medium meets the stop criterion at 6,000 iterations, with residuals of 1e-7 to 1e-10. The fine run's p_min still decays by 70, 51, 37, 27, 18 Pa per 500 iterations at 8,000; extrapolating geometrically gives about −7,130 Pa and σ_i ≈ 1.423, the same as the reported 1.4227 (tail 0.26% of Δp, stated in the text) |
| `summarise.py` (via the zip) and `verify_numbers.py` | Clean unzip of the 6.7 MB package and `python3 -I summarise.py --from-zip` reproduce the repo `results.json` exactly. `verify_numbers.py` PASS, now 32 checks |
| Zip | No `/home`, `/tmp` or `/root` strings in any file, including inside the gzipped logs (the headers now read `valve/cases/...`). The only match is the substitution rule in `make_zip.py` |
| PDF | 22 pages. The last page holds the references and the "How to cite" box (2,310 characters), so it is not blank. No raw TeX. Every footer reads Issue 32 |
| `print_pdf.py` | Identical to `main` at V5.124, fetched with `gh api` (that file last changed in V5.123) |
| Headless, 1280 and 390 px: page built in a scratch copy with `add_journal_paper.py` (/tmp/rt32/site), and the preview | No console errors. Cycles by itself. Every view keeps animating after it is picked, including "Choking" and "Compare all". Smallest text 11 px. No overflow. Embedded JSON is identical to the source. (At 390 px an element screenshot scrolled the canvas off-screen and the visibility pause stopped it, which is intended; with the canvas in view all six views animate.) |

### Findings

| ID | Status | Evidence |
|---|---|---|
| M1 | **Fixed** | Section 7 now attributes the 3.5% gap to the k–ω discretisation, and the scheme check (K_v 36.13, σ_i 1.534, single-phase F_L 0.822) is reported. Matched runs confirmed by rerun: K_v 34.89, choked flow 69.4 m³/h, F_L 0.889. The ±2% budget is plausible but slightly optimistic; see n1 |
| M2 | **Fixed** | σ_i 1.371 / 1.395 / 1.423 and GCI 5.9%; K_v 34.92 / 35.24 / 35.51 and GCI 2.3% (3 × 0.786%). The fine-mesh extrapolation is stated honestly (Sections 4.3 and 7). The coarse run's window mean is defensible: p_min is constant and Δp varies by 0.12% |
| M3 | **Fixed** | Developed inlet confirmed. C 0.6066 / 0.6052 / 0.6043, extrapolated 0.6032 (−0.94%), reported as outside ±0.7% in Section 5, the abstract and Conclusion 1. The profile effect (0.1%) is separated from the model |
| M4 | **Fixed** in the paper; **Partly** in the live figure | Only full lift is compared (x = 0.70 on the fine mesh: 0.70/0.35 = 2.0, 0.70/0.2 = 3.5). The travel caveat and the geometry caveat are in. The live figure still draws the 0.2–0.35 band on the **half- and quarter-lift** views (labelled "at 75% travel"), which the paper now says have no comparable figure. See n4 |
| M5 | **Fixed** | Section 8 says "cold liquid feed (850 kg/m³)", gives C_v 1.87 of 25 near the seat, uses the quarter-lift p_min of 146 kPa(a) (571.3 − 1.4618 × 291), and notes that the rated x = 0.26 is inside the range |
| M6 | **Fixed** | Consistency-check wording. F_L 0.89 ± 2% with a budget. Single-phase trim F_L 0.865 (coarse) / 0.849 (fine) reported. The callout and conclusions are now "first estimate, to be confirmed by test" |
| m1 | **Fixed**, one new error | Time constants and drift of the choked runs are stated, and the tap readings 74 / 48 / 33 kPa(a) are explained. New error: see n2 |
| m2 | Fixed | |
| m3 | Fixed | "Choking independent of pipe size; incipient and critical showed a size effect" |
| m4 | Fixed | Kiesbauer (2001), *Hydrocarbon Processing*, with the dead link noted |
| m5 | Fixed | Contoured-plug wording; ISO 5167-2:2022 noted |
| m6 | Fixed | Wedge and eddy caveat in Limits; "in our set-up" for the solver failure |
| m7 | Fixed | Tap-to-tap friction, 0.14 velocity heads |
| m8 | Fixed, wording | Residuals are stated, but "p, U, k and ω below 9 × 10⁻4" holds only without U_z, the wedge's out-of-plane component (0.04 on the coarse trim, 0.014 on the medium orifice). The superscript is also broken ("10⁻4"). See n3 |
| m9 | Fixed | σᵢ defined correctly in "Compare all"; meshes named on the markers; F_L subscripted |
| m10 | Fixed | Figure 3 panels share one scale and grid |
| m11 | Fixed | Figure 5 is redrawn with the outlet pipe, set and tap pressures, lighter vapour, and the seam bridged and explained in the caption |
| m12 | Fixed | Ticks at 24k / 49k / 99k; alt text corrected |
| m13 | Partly | The caption maths is now whole KaTeX and Table 3 is reworded. References 8–10 in the PDF still end in truncated "…" URLs (likely house PDF style; the link targets may be complete) |
| m14 | Fixed | Appendix uses K_v 34.9 with F_L 0.89 and prints a choked flow of 69.3 m³/h, against the solved 69.4 |
| m15 | Fixed | Zip paths scrubbed; RESULTS.md lists cavitating cell counts |
| m16 | n/a | |

### New findings from the fixes

**B1 (blocker for integration, not for content): Issue 32 is already taken on `main`.**
- `gh api` on `main` shows V5.124 (commit 191814ea, 2026-12-06 05:29 UTC): "Journal Vol. 106, Issue 32, review of 'Mighty Models, Terrible Teammates'".
- `assets/journal/pdf/chmltech-journal-vol106-issue32.pdf` already exists on `main`.
- Issues 29, 30 and 31 are also on `main`.

*Fix:* Renumber this paper to Issue 33, or the next free number at merge: file names, `paper_v106_i3x.py`, `vlv3x.*`, PDF name, cover, preview, build.py and the red-team file. Also rebase on V5.124, which changed the equation layout on phones; recheck the build after the rebase.

**n1 (minor): F_L budget, run-length term.**
- The matched choked runs (60 and 30 kPa set) were still rising almost linearly at 0.06 s, by 0.08–0.14 m³/h per 5 ms. The step ratio is only about 0.88, so a geometric extrapolation of the 60 kPa run gives about 70.0 m³/h, roughly +1% over the 69.33 window mean.
- "The last choked flow differed from its window average by up to 0.2%" is literally true but understates this.
- With about 1% for run length, the RSS budget is about 2.3%. The run-length bias is one-sided upward and the mesh bias one-sided downward, so the symmetric "0.89 ± 2% (0.87–0.91)" is about right but should say so.

*Fix:* Use about 1% for run length, or state the direction of each term.

**n2 (minor, factual): the trim cavity distance is misstated.** Section 6.2 says "The trim's cavity stayed 4.3 diameters or more short of its tap". `reach.json` gives the trim cavity's **reach** as at most 4.26 D past the valve, and the tap is at 6 D, so the cavity stayed **at least 1.7 D short** of the tap. The placeholder `tap_reach` uses the maximum reach.

*Fix:* "reached at most 4.3 diameters past the trim, short of the tap at 6 D".

**n3 (minor):**
- Say "p, axial and radial U, k and ω" (or note the wedge U_z), and fix "10⁻4" to 10⁻⁴.
- Figure 4 caption and Figure 5 labels: the tap readings and vapour volumes (34, 238, 325, 387 cm³) are the means over the last 0.02 s, not values "at the end of the run". The end values are 43, 284, 390 and 466 cm³. The same applies to "to 387 cm³ in the last".
- The abstract's "moved its K_v by 3%" should be 3.5%, as in the body.

**n4 (minor):**
- The live figure's half- and quarter-lift views still show the 75%-travel onset band. Drop it there, to match Section 6.3.
- Its choking view, and Figure 4(b), draw the IEC curve with the first sweep's F_L = 0.88, while the paper's headline is the matched 0.89. Add the 0.89 curve, or label the 0.88 curve "first sweep".
- In Figure 4(b) the dotted choke line runs through the legend text "F_L = 0.90".

### Verdict

**Content: PASS.** All six majors are fixed and confirmed by reruns, which reproduce the builder's runs bit for bit. Fifteen minors are fixed and m13 is partly fixed. The new items n1–n4 are minor wording or figure-label points that do not change any conclusion.

**Release: HOLD on B1.** Issue 32 is already published on `main` (V5.124). The paper must be renumbered to the next free issue, rebased on V5.124 and rebuilt before merge. The n2 sentence should be corrected in the same pass.


## Renumbering note (7 Dec 2026)

Renumbered to Issue 34 at integration; content unchanged. (Issues 29, 30, 32 and 33 were taken on main by other papers while this one was in review.)
