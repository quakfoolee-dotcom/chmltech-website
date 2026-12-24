# Red team: "How fast can you add permanganate? CFD of hot spots in graphene oxide oxidation" (Vol. 106, issue provisional 55)

Reviewer: independent red team, 23 Dec 2026. Worktree `/home/claude/cw-go` (branch `journal-go-oxidation-cfd`, uncommitted). Scratch work in `/tmp/rtgo/`. Nothing was left running.

## What I reran

| Check | Result |
|---|---|
| Clean unzip of `assets/journal/code/chmltech-graphene-oxide-oxidation-cfd-model.zip` (6.0 MB unpacked, 487 files, no meshes or fields), `python3 -I summarise.py` | `results.json` is byte-identical to the worktree copy and to the zipped copy. `gocfd_appendix.py` is identical to `assets/journal/code/gocfd_appendix.py` |
| `python3 -I verify_numbers.py` (clean unzip) | 0 failed, 0 skipped. It does not check any hand-typed number |
| Independent lumped model of Le 2023 (`/tmp/rtgo/mylumped.py`: my own code, with Craig & Vinal values typed from the NIST scan) | A 5.64 K (builder 5.62), B 2.48 K (2.48), B heat multiple 3.78 / 6.14 / 11.05 at UA 0.5 / 1 / 2 W/K (builder 3.78 / 6.16 / 11.1), C 79.1 K (79.2), dilution-heat fraction 0.774 (0.77), 93% acid with 25 °C water 65.7 K (builder 66.8; small difference from cp handling). The calibration arithmetic reproduces |
| Fig. 3A digitisation (my own pixel extraction at 200 dpi) | All 17 points agree within 0.1 °C and 0.2 min. The builder's reading is correct |
| v10 2-min quench rerun in CFD (`energy.c` recompiled, 277 s) | Reproduces T_max 134.50 °C, mean 82.53 °C and 23.89% above 100 °C exactly |
| Same run with the corrected Craig & Vinal value (n = 1: 16.72) | Identical results. In the CFD the local acid fraction never goes above 0.762, so the typo does not reach the solved quench (see M1) |
| Closed-form batch balance (`heat.lumped_feed`) against my own explicit ODE | Agree to 0.01 K (e.g. 100 L, 3× charge dumped at once: peak 53.23 °C) |
| Flow logs | No "No Iterations 0" in any SRF or pimple log. One case has 817 empty pimple restarts (see m10) |
| Headless page at 1280 and 390 px (Playwright, local server, stopped afterwards) | No console errors, no 4xx responses, no horizontal page scroll. The live figure animates and keeps animating after a view is picked |
| References (Crossref, doi.org, NIST nvlpubs) and the 9 `/post/` links | All DOIs resolve to the papers stated. Lakhe author list confirmed: Lakhe, Kulhanek, Zhao, Papadaki, Majumder, Green. Tran 2016 has a Crossref correction (not cited in the paper, so no action). All 9 `/post/` links return 200 on www.chmltech.com and exist locally |
| Site-wide files | 202 post pages change only the "All N articles" count. `index.html` 283→284, plus one `sitemap.xml` URL and one entry each in `finder.json`, `journal_pages.py`, `seo_titles.py` and `build.py`. Nothing else changed (209 files) |

## Blockers

**B1. The CFD check of the split (Section 4.5, Figure 7 and the calculator header) did not test the coefficients the paper publishes, and the text misreports what it found.**
- *Evidence.* `studies.check()` reads `results_scale.json`, where `excess_per_F = excess_end / F_ref`. That is the excess at the end of the window, not the fitted, extrapolated `c` that `summarise.py` puts into Table 4, the abstract and the calculator.
- So the 1,000 L check was fed in 16.4 min, not the 18.7 min ("19 min") of Table 4 and the abstract. The 100 L check was fed in 37 s, not 40 s.
- Recomputed with the published `c`, the split predicts 57.5 °C for the 1,000 L run against 57.3 °C from CFD, an error of −0.26 K. It predicts 58.3 °C for the 100 L run against 24.6 °C. The "+2.3 K, so add a few kelvin" finding belongs to the window-end `c`, which the paper does not use.
- The headline feed time (19 min at 1,000 L) was therefore never solved whole in CFD.
- *Fix.* Rerun `check` with `excess_per_F` from `results.json` (the extrapolated `c`), or keep these runs but say plainly that they used the window-end `c`. Report both predictions. Then rewrite 4.5, the Figure 7 caption and alt text, the calculator header line ("2-3 K too low for a slow one") and conclusion 3.

**B2. The paper misreads Lakhe et al. on the 16 K adiabatic rise (Section 4.2, "Lakhe et al. measured…" paragraph).**
- *Evidence.* Lakhe Table 5 (accepted manuscript, NSF PAR 10250550) gives:
  - at 10 °C: solution 116 + reaction 9 = 125 kJ/mol, adiabatic rise **7 K**;
  - at 33 °C: 117 + 129 = 246 kJ/mol, adiabatic rise **16 K**.
- The 16 K is for the full heat. It is not a value "between" the feed-only and full-heat cases "as it should if part of the oxidation heat is released during the feed". For the same heats the model gives 10.6 K (against Lakhe's 7) and 21.0 K (against Lakhe's 16).
- The model's heat capacity for the charge, 676 J/K, is therefore about 25–35% below what Lakhe's numbers imply (876–1,017 J/K for "about 500 g of reaction mass").
- The paper also says Lakhe's "heat capacity and liquid mass were not reported". Lakhe states 460 g of sulfuric acid and about 500 g of reaction mass, and has an adiabatic-calculation SI.
- *Fix.* Rewrite the paragraph: same heats, model 10.6 and 21.0 K against Lakhe's 7 and 16 K. The model's m·cp is about 30% lower than Lakhe's, which makes the model's mean rises (and the hold bracket) high by about that much. Cite Table 5 values for both temperatures, and correct the "not reported" sentence.

## Majors

**M1. Craig & Vinal Table 1 value transcribed wrongly (`props.py`).**
- `PHI_KCAL` at n = 1.0 is 18.72 kcal/mol. The NIST scan (RP1294, p. 477, column 5) prints **16.72**, and column 4 + 5.02 = 11.70 + 5.02 = 16.72. The 18.72 is an OCR error.
- It understates the adiabatic mixing temperature for acid fractions 0.76–0.95, by up to 39 K at y = 0.88 (90 °C instead of 129 °C). That produces the spurious kink in Figure 8a, where the curve drops from about 160 to 85 to 76 °C.
- The peak (167 °C at y 0.67), the final-mixture values (114 and 94 °C) and all CFD quench numbers are unaffected. I verified this by rerunning the v10 quench.
- *Fix.* Set 16.72. Optionally add n = 1.5 (14.87) and 93.19% (20.35). Regenerate Figure 8a and the appendix data. Also change "partial molar enthalpies" to "relative apparent molal heat contents (Φh − Φh°)": that is the quantity tabulated and used.

**M2. The "dissolution step passes" result rests on assumptions Le et al. do not support.**
- Le 2023 §2.2 says KMnO₄ dissolved "for 30 min without significant exothermic heat". The text mentions a 29 °C water bath only for step 2 ("put in a water bath", §2.3).
- Half the predicted 5.6 K rise is the flask warming from the measured 26.1 °C to the assumed 29 °C bath. The heat-only part is 2.8 K (my rerun with the bath at 26.1 °C).
- With no bath (UA 0.2 W/K) the model gives 10.5 K and fails.
- *Fix.* State that step A passes only with the assumed bath, and that half of the predicted rise is bath warming. Soften "the dissolution heat … is supported by one measured step" in 4.1 and the abstract.
- (Supporting point, worth adding: the measured cooling after the step-B peak, 41.1 → 32.0 °C in 15 min, implies UA ≈ 0.95 W/K. That supports the central B multiple of about 6.)

**M3. The Mn₂O₇ statements leave out the cited source's main safety finding.**
- Dreyer 2010 does say Mn₂O₇ "is known to detonate when heated to temperatures greater than 55 °C or when placed in contact with organic compounds".
- But Lakhe 2020, cited for the 55 °C limit, found no violent decomposition up to 95 °C in ARSST tests at 75 and 150 mg/mL. They conclude dilute Mn₂O₇ "is not likely to be explosive at 55 °C". They also note that solid Mn₂O₇ self-decomposes above 65 °C, is shock-sensitive, and is ignited by organics.
- I could not confirm that Dimiev & Tour 2014 states the 55 °C figure.
- *Fix.* In the Introduction and Table 1, call 55 °C a conventional design limit from Dreyer. Report Lakhe's ARSST result and its caveats (organics, solid or concentrated Mn₂O₇). Cite Dimiev only if it says this.

**M4. Scale-up and quench results are still labelled "safe" in places that carry no what-if caveat.**
- Live figure "Compare all" heading: "Shortest safe feed and pour, four vessels".
- Readouts: "55.0 °C (below 55 °C)" in green, and "55.0 °C (above 55 °C)" at the same value (a rounding flip).
- Appendix title "A Safe-Feed Calculator", download label "Safe-feed calculator", calculator docstring "Safe permanganate feed rate".
- Table 4 caption ("keeps every cell below 55 °C") and Table 6 / Figure 8c caption ("shortest safe pour") have no what-if wording.
- Table 4 lists whole-charge feed times of 15 s to 1.5 min for Lakhe's recipe. The paper's own check (B1) shows the split is invalid for such fast feeds (24.6 against 55 °C). Accumulation of unreacted oxidant is not part of the criterion.
- *Fix:*
  - Rename these to "what-if" or "model" feed and pour times.
  - Put "what-if on the published heats, not an operating limit; calorimetry and a hazard review (e.g. HAZOP / reaction hazard assessment) come first" in every table and figure caption that shows a time.
  - Mark or drop the 1× column in Table 4 as "outside the range where Eq. (2) was checked".
  - Fix the 55.0 °C rounding flip.
  - Make the calculator refuse to run, or warn loudly, outside 10–1,000 L and 50–200 cP. Today 5,000 L silently uses the 1,000 L `c`.

**M5. The paper never points readers to calorimetry and hazard review as the safety basis, apart from one line.**
- Only "Calorimetry of one's own recipe … comes before" in Section 5 and the Limits.
- *Fix.* Add one clear statement to the abstract or Introduction and to the Conclusions: the paper is not a safety basis. Name RC1/ARC/ARSST testing, MTSR / accumulation assessment (Stoessel) and a formal hazard review before any scale-up. Repeat it in the README and in the calculator's printed output.

**M6. "The amount of permanganate per batch, not its feed rate, is the larger hazard" (conclusion 5, Section 5, Table 5 text) is stated as general.**
- It holds only under the model's assumption that almost all oxidation heat is released after the feed (Lakhe's 10 °C feed). With a warmer or slower feed, reaction during the feed lowers accumulation, and feed rate matters.
- The hold bracket also uses multiples (3.8 and 6.2) fitted against 129 kJ/mol but applied to 133 kJ/mol. It leaves out the 11.1× upper end that the abstract quotes: 35 + 11.1 × 11 ≈ 157 °C.
- *Fix.* Make the conclusion conditional ("in this model, where the oxidation heat is released after the feed…"). Use one Lakhe value consistently: Table 5 at 33 °C gives 129, Fig. 3 average gives 133; state which and why. Bracket 3.8–11.1 or explain why 11.1 is left out.

**M7. Several hot-spot comparisons rest on heavy extrapolation, not on the solved runs.**
- Window-end against fitted `c`: τ = 10 s runs at 10 and 100 L are extrapolated 4.6–5.9× (40 s windows, fitted t_mix 144–190 s). The lab continuous runs are extrapolated 4.1–6.4×. The 10,000 cP, 1,000 L run is extrapolated 13× (t_mix 688 s against a 65 s window).
- So "about 21 times more" for the 10,000 cP paste (Section 4.3) is mostly the fit. The window-end ratio is 3.3.
- "The turbulence model's extra mixing alone lowers the excess several-fold" compares laminar at τ = 10 s (4.6× extrapolated) with SST at τ = 60 s. Both the model and τ differ. Window-end values differ by 1.9×.
- `TAU_FACTOR` 1.403 in the calculator is a median of these extrapolated τ = 10 ratios.
- *Fix.* Compare like with like (same τ; window-end and fitted values side by side). Drop or qualify "21 times" and "several-fold". State the extrapolation ratio, or require t_mix < window for any `c` used.
- Also, Section 4.4 says "In every scale-up run the excess … was still growing" and "one to four minutes", but Table 4 marks 10 L 50 cP SST as settled (t_mix 13 s), and t_mix runs from 13 to 688 s.

**M8. The mesh-convergence caveats are honest in the paper but contradicted elsewhere.**
- The text correctly says no order could be defined (0.107 / 0.180 / 0.386 K; each refinement raised the excess by 67% and then 115%).
- `summarise.gci3` takes `abs(log(e32/e21))`, so it reports p = 2.67 and GCI 37% for a diverging sequence. Those figures are in `results.json` and `RESULTS.md`, which ship in the zip.
- The Limits bullet "The batch-balance part of the answer, which dominates, does not depend on the mesh" contradicts Section 4.4: in every scale-up case the hot spot, not the balance, set the limit (e.g. 19 against 4.8 min).
- With differences growing on each refinement, "a factor of two" is a lower bound, not an estimate. The sensitivity uses only ×2.
- *Fix.* In `gci3`, flag the case where |e21| > |e32| (diverging) and set p and GCI to None. Rewrite the Limits bullet. Say the hot-spot term, which sets the feed times, is mesh-dependent by an unknown factor of at least 2, and add a ×4 sensitivity.

**M9. The frozen, time-averaged flow leaves out the mixing done by the resolved fluctuations.**
- 14 of 22 flows are unsteady, with rms 6–9% of tip speed. That is comparable to the secondary loop ("a few per cent to a fifth of the tip speed") that carries the warm layer down.
- The laminar unsteady cases (lab 200 rpm 50 cP, 10 L 200 cP, 10 L 50 cP) get no eddy diffusivity at all. The SST scale-up averages cover only 4 revolutions (16–17 snapshots).
- *Fix.* Add this to Method 3.3 and the "Frozen flow" Limit. It probably makes the hot spot conservative in the laminar cases, but its size is unknown. Note the short averaging window, or show a 4- against 8-revolution comparison for one case.

**M10. The quench criteria and wording are inconsistent, and "boiled locally" is not supported.**
- Table 1 sets "no more than 0.1% of the liquid above 100 °C". The code (`summarise` qsafe), Section 4.6, Figure 8c and the live figure use "hottest cell below 100 °C".
- Conclusion 6 says the acid "boiled locally". The model has no phase change, and the hottest cell is acid-rich (y > 0.6, T_max_acidrich = T_max). At that strength the boiling point is well above 100 °C (roughly 115 °C at 40% and about 140 °C at 60% H₂SO₄, handbook values; confirm).
- The quench decomposition was also not like-for-like tested. For the whole v10 2-min pour, lumped peak + its own tail excess = 109.1 °C against 134.5 °C in CFD (`T_max_decomposed` in `results.json`). The published method stays conservative only because it takes the largest excess per kg/s from the slow-pour windows, and those windows were still rising by about 5–7% at their end.
- *Fix.* Make the criterion consistent. Replace "boiled" with "exceeded 100 °C (near the boiling point of the more dilute mixtures)". Add one sentence on the v10 decomposition test and on why the max-excess rule is conservative.

**M11. Figure alt text contradicts the figures.**
- Fig. 7 alt says the hottest cell "stops at the predicted peak within a fraction of a degree". The figure shows −30.4 K and +2.3 K.
- Fig. 9 alt says halving U "cuts the safe rate the most" and the hot-spot factor "moves it least". The figure shows heat ×2 (−66%) is largest and k (−8%/+6%) is smallest.
- Fig. 8 alt says the curve rises "from zero" and falls "to zero at pure acid". It runs from about 25–30 °C to about 30 °C.
- The Limits "Jacket" bullet ("moves the safe rate more than any other input") contradicts Section 4.7, where the heat moves it most.
- *Fix.* Rewrite these four.

**M12. Issue number clash.**
- `ISSUE = 55` and the PDF is named `chmltech-journal-vol106-issue55.pdf`. The self-supervised anomaly-detection literature review was also drafted as Vol. 106 Issue 55 (provisional, Dec 22; from the user's project memory, not from this repo).
- origin/main currently ends at Issue 54.
- *Fix.* Set the number at integration, and rebuild the PDF, page, appendix header (`paper_issue.py`) and zip together.

**M13. The live figure is not usable at 390 px in "Compare all", and is clipped at 1280.**
- At 390 px the legend overlaps the bars, the value labels overlap each other ("8.1 min/7.7 min"), and "36 min" and the axis note are cut off.
- At 1280 px the legend entries are cut off ("Feed, batch balan", "Feed, with hot spo") and "36 m" is clipped.
- "Compare all" also shows a Lab value (45 s, from the lab continuous run with a 6.4× extrapolated `c` and 100 rpm < 200 rpm reversed) that the paper reports nowhere.
- Screenshots: `/tmp/rtgo/shots/gox_all_390.png`, `gox_all_1280.png`.
- *Fix.* Wrap or stack the legend, right-pad the labels, and drop or footnote the Lab bar.

## Minors

- **m1. Text bug.** "the batch balance alone allows feeding the charge in any at 100 L" (4.4; conclusion 3: "against any and 4.8 min"). → "allows the whole charge to be added at once at 100 L".
- **m2. Slow-stirring factor.** It is 3.6 in 4.2, but "about twice as large" and "doubled" in Section 5 and conclusion 2. Use 3.6.
- **m3. Wrong cross-reference.** "Section 4.4 applies that factor as a sensitivity": it is Section 4.7.
- **m4. Re range wording.** "the scale-up flows at 50 and 200 cP (Re about 600 to 11,000) with the k–ω SST model". The Re 578 flow (10 L, 200 cP) was laminar, so the SST range is 1,246–10,740. Also, lab 100 rpm 50 cP is described as "did not settle". Its transient run is steady (rms 5×10⁻⁶ of tip), so say SIMPLE did not converge and the transient settled.
- **m5. Spelling.** "oxidised" (3×) and "digitised" (2×) should be "oxidized" / "digitized" (Canadian -ize). The other journal papers use -ize. "sulphuric" in the Vinal & Craig title is original and fine.
- **m6. Heat-of-oxidation value.** 129 kJ/mol (lumped, back-calculation) and 133 kJ/mol (Table 1, hold) are both in Lakhe (Table 5 at 33 °C; Fig. 3 average). State which is used where.
- **m7. Hand-typed numbers to tie to `V`.** "3.8 and 6.2" (Table 1, Table 5, hold para), "0.94 m/s" and "200, 86, 40 and 18 rpm" (Fig. 1 caption and alt), "84% density difference", "70% of the tip speed", "a few per cent to a fifth", "less than 10%", "four to eleven", "about a quarter", "one to four minutes", "more than 30 K". All are currently right or near except "one to four minutes" (M7) and "four to eleven" (3.8–11.1, so "about four to eleven" is fine).
- **m8. Pre-registration record.** The STATUS band says "using inputs fixed in advance (central values below)", but no central values are listed. STATUS clock times also do not match the filesystem or event log: "11:20 DONE" was written at 10:20 UTC, and "10:25 flows done" while `STATUS_events.log` has the flow queue done at 10:07 UTC. The order (band before comparison) cannot be confirmed from files. lumped.py was last edited 3 s before `lumped_le2023.json` was written. No sign of tuning, since B fails 6× and C fails, but the paper should not imply an audited pre-registration. Record the central inputs and a UTC timestamp.
- **m9. Zip is stale.** The zipped `STATUS.md` differs from the worktree copy (STATUS was edited after the zip). Rebuild at the end. `RESULTS.md` scale table lacks rpm and mesh-level columns, so the two lab rows and the two 100 L 50 cP τ = 10 rows look like duplicates.
- **m10. Harmless pimple busy-loop.** `cases/v10_86rpm_200cP_laminar_medium/transient` has 825 pimple logs, 817 of them empty (endTime already reached), run for about 7 min. The average is fine: 32 snapshots over 8 revolutions, per `avg.json`. Its `flow_status.json` target (5.60 s) disagrees with `avg.json` (8+8 revolutions, 11.21 s). Fix the loop guard in `pimple.run` and note the 8+8 averaging for this case.
- **m11. Figure 6.** In (a), the "50 cP, τ = 10 s" line mixes laminar (10 L) with SST (100 and 1,000 L) without saying so. In (b), the label "Balance alone: no limit below 1,000" overlaps a marker, and the tick labels read "3×10¹, 2×10¹". Mark the model per point and use plain tick labels.
- **m12. Quench viscosity.** 2.5 cP is used for a quench mixture at 5–90 °C. Vinal & Craig (40%) give about 2.4 cP at 25 °C, but about 1 cP hot and over 3.5 cP at 5 °C. State it as a single assumed value.
- **m13. Vessel volume.** The "1,000 L" vessel holds 990 L (the shaft is excluded); the same applies to 10 and 100 L. Fine, but say "working volume".
- **m14. Le's bath temperature.** The paper says "29 °C bath". Le: "Ambient water at room temperature ~29 °C" for step 2 only (see M2).
- **m15. Dimiev & Tour 2014.** Cited for the 55 °C decomposition. Not verified; drop it or confirm.

## Checks that passed

- The pre-registered band rule in `lumped.band()` matches STATUS (±25% or ±2 K).
- Verdicts A pass, B fail, C fail are applied as written, and the "what-if" consequence is applied in the abstract, Limits and Conclusions.
- Implied heat factor 3.8–11.1 and quench factor 77% are confirmed independently.
- Properties: cp table matches Craig & Vinal Table 2 (all 28 points). 96% acid cp 1.459 kJ/kg·K. Density 1,835 kg/m³. The Ocaña dilute-density fit gives a plausible 1,299 kg/m³ at 40%, 300 K.
- Jacket h from the Uhl–Voznick anchor correlation checked by hand: 10 L, 50 cP, U 266 W/m²·K.
- NIST links resolve to RP1294 (Craig & Vinal 1940) and RP566 (Vinal & Craig 1933).
- Energy solver:
  - Explicit Euler with a van Leer TVD limiter, CFL 0.4 summed over outflow and doubled diffusion. Stable, and no overshoot in the validation.
  - Fixed-size feed zone (0.1T cube near the surface), rotating at −Ω in the SRF frame.
  - Divergence correction term present; validate.py results reproduced from `validation.json` (not rerun: it needs the lab case, and the outputs match the paper).
  - SRF set-up correct: SRFWallVelocity on wall and bottom, noSlip on anchor and shaft, slip lid. SST uses Spalding nut, omega and kqR wall functions.
- Location "Vancouver, BC, Canada"; no "Drawn by the author" lines; the PDF (27 pp) matches the current JSON.
- The 9 internal links work.
- The zip excludes the 1.6 GB of cases and studies binaries and reproduces outputs.

## Verdict

**FAIL.** There are two blockers:
- B1: the CFD check of the split did not use the published coefficients, and its conclusion is misreported.
- B2: Lakhe's 16 K adiabatic rise is misread.

Thirteen majors remain, mainly:
- a property transcription error (M1);
- a weak step-A "pass" (M2);
- incomplete Mn₂O₇ evidence (M3);
- "safe" wording without caveats in the figure, calculator and tables (M4/M5);
- extrapolation-driven comparisons (M7);
- mesh and frozen-flow caveats (M8/M9);
- quench criterion and "boiling" (M10);
- wrong alt text (M11);
- an issue-number clash (M12);
- mobile layout (M13).

The numbers pipeline itself is sound and reproducible: summarise is byte-identical, verify_numbers passes, and an independent lumped model and a CFD rerun agree. After the fixes, rerun `studies.py check` with the published `c`, then `summarise.py`, the figures, the build, the PDF and `make_zip.py`, and repeat the clean-unzip test.

---

## Confirmation pass, 23 Dec 2026 (17:40–18:00 UTC)

Every claim below was checked by rerunning something, not by reading the builder's notes. Scratch work is in `/tmp/rtgo/` (`unz2/`, `chk_rerun.py`, `chk1000.py`, `pw2.json`, `shots/v2_*`). Nothing was left running.

### What I reran

| Check | Result |
|---|---|
| Clean unzip of the new zip (6.1 MB; includes `lumped_stepA_variants.json`), then `python3 -I summarise.py` | `results.json` is byte-identical to both the zipped copy and the worktree copy (22 flows, 24 lab runs, 17 scale runs, 9 quench runs). Zipped STATUS, README and RESULTS match the worktree |
| `python3 -I verify_numbers.py` | 0 failed, 0 skipped (43 checks, including "hand-typed numbers listed with a source: 76 of 76") |
| B1: 100 L, Lakhe recipe from 10 °C, independent CFD rerun with `energy.c` recompiled, using the published fitted c (66.807 K per mol/s) | Feed time 40.0 s; hottest cell **24.549 °C**, mean 18.177 °C. Matches `results_check.json` (24.549) |
| B1: 1,000 L, three times the permanganate from 30 °C, independent CFD rerun with c = 13.861 | Feed time 1,124 s (18.74 min); hottest cell **55.005 °C**, mean 47.088 °C. Matches (55.005) |
| B1: 10 L check (53.72 °C at 8.1 min) | Not rerun: it would take over 10 min. Its key uses the published c (1,414.39), consistent with the code path verified above |
| Step-A variants, with my own independent lumped code | Bath at 26.1 °C gives **2.76 K** (file: 2.75). No bath (UA 0.2 W/K, air at 26.1 °C) gives **8.69 K** (file: 8.68). Confirmed. With air at 29 °C it would be 10.5 K; the paper does not say which air temperature it assumed (minor) |
| Craig & Vinal value in `props.py` | n = 1.0 is now 16.72. Figure 8a is a smooth curve (about 160 °C peak, falling to about 30 °C at pure acid) |
| House checks on the built JSON (agentic `build.check`, run read-only with `-B`) | **4,800 words** (abstract included), no errors, every equation referred to. This is inside the 3,000–4,800 house check but exactly on the upper limit. SPEC.md still says 3,000–4,500 for rewrites; this is a new paper, so the build check governs |
| Headless page at 1280 and 390 px | No console errors, no 4xx responses, no horizontal scroll; the figure animates before and after a view is picked. "Compare all" is clean at both widths: legend wraps, no clipping, Lab bar removed, heading "What-if shortest feed and pour (not operating limits)". Readouts say "55.0 °C (at or above 55 °C)", with no below/above flip |
| PDF `chmltech-journal-vol106-issue0.pdf` | **29 pages**, header "Vol. 106, Issue 0". No standalone "safe"; no "boil" except "local boiling and spattering" in Section 2 (a hazard statement). Layout looks clean on a contact sheet |
| "Safe" wording across paper JSON, page, PDF, `gox.html`, `gox.js`, estimator and README | None left (only "safety" and "safety basis"). README says "not a safe operating limit", which is fine |
| Estimator | Prints "NOT a safety basis". It warns outside 10–1,000 L and 50–200 cP, and for feeds shorter than a few minutes. Table 4 cases reproduce: 100 L 7.7 min; 1,000 L 18.9 min |
| Site-wide files | Unchanged in kind: 202 count-only post-page edits plus index, insights, sitemap, finder, journal_pages, seo_titles and build. Two tracked `__pycache__` files (`agentic/jmark`, `figure-scripts/style`) are modified by the builder's 17:34 build; keep them out of the commit. My own read-only word-count attempt overwrote the untracked `proc/__pycache__/build.cpython-313.pyc` (same source, harmless) |

### Item by item

**Blockers**

| ID | Status | Evidence |
|---|---|---|
| B1 | **Fixed** | `check()` reads the fitted c from `results.json`. My reruns give 24.549 °C (100 L) and 55.005 °C (1,000 L) at the Table 4 rates. Section 4.5, the Figure 7 alt text, conclusion 3 ("held to within 1.3 K") and the estimator header all agree |
| B2 | **Fixed** | Section 4.2 now reads Lakhe Table 5 correctly: 7 K for 125 kJ/mol and 16 K for 246 kJ/mol, against the model's 10.5 and 20.7 K. It explains the heat-capacity gap (876–1,017 against 676 J/K) and gives the masses (460 g against 463 g). Arithmetic checked |

**Majors**

| ID | Status | Evidence |
|---|---|---|
| M1 | **Fixed** | `PHI_KCAL[n=1]` is 16.72; Figure 8a is smooth; the text says "relative apparent molal heat contents (Φh − Φh°)" |
| M2 | **Fixed** | Section 4.1 and the abstract say step A passes only with the assumed bath, give 2.8 K heat-only and 8.7 K with no bath, and quote Le's "no significant heat". Remaining gap: the paper does not state the 26.1 °C air temperature behind the 8.7 K (with 29 °C air it would be 10.5 K) |
| M3 | **Fixed** | Introduction and Table 1: Dreyer's "detonate above about 55 °C / organics", plus Lakhe's ARSST result (no violent decomposition up to 95 °C at 75 and 150 mg/mL), with the caveats about solid or concentrated Mn₂O₇ and organics. 55 °C is called a conventional design limit. Nit: ARSST is pseudo-adiabatic with external heating, not simply "adiabatic tests" |
| M4 | **Fixed** | "What-if, not an operating limit" wording is in the Table 4, 5 and 6 captions, the Figure 6, 8c and 9 captions, the live figure, the estimator and the download label. Table 4's 10 °C column is bracketed as outside the checked range, and the estimator warns on volume, viscosity and short feeds. Remaining nit: the live figure's "Lakhe recipe, 10 °C start" scenario shows minute-scale feeds without the "outside the checked range" warning (minor, see N2) |
| M5 | **Fixed** | A "This paper is not a safety basis" box opens the Introduction and the Conclusions, and the abstract repeats it. It names RC1/ARC/ARSST testing, accumulation and MTSR assessment, and a formal hazard review |
| M6 | **Fixed** | Hold bracket at 129 kJ/mol with ×1, 3.78, 6.16 and 11.11 (`results.json`), giving 46, 76, 102 and 156 °C, and 68 °C for 3× on ×1. Text and conclusion are conditional ("in this model, where the oxidation heat comes after the feed… with a warmer or slower feed… the feed rate matters again") |
| M7 | **Fixed** | Extrapolation factors in `results.json`: Table 4 runs 1.0–1.8; τ = 10 s scale runs up to 5.40; lab continuous runs 5.58 (not used in the paper or the live figure); 10,000 cP run 11.7. The paper quotes 1.0–1.8, "up to 5.4" (τ = 10 s), 4.2 and 1.6 (10 L laminar and SST at the same τ, now like for like), "3.3 times" at window end for the paste, "12-fold… not used", and "up to about 12" in Limits. Nothing is quoted beyond what these support. "21 times" and "several-fold" are gone |
| M8 | **Fixed** | `gci3` flags diverging sequences. For the excess, `results.json` has p, GCI and extrapolated value all null with `diverging: true` at both τ values. Only the converging peak temperature at τ = 10 s keeps a GCI (0.03%), which is legitimate. The paper reports no order or GCI, calls factor 2 a lower bound, adds a ×4 sensitivity (48%), and the Limits now say the feed times are mesh-dependent |
| M9 | **Fixed** | Sections 3.2 and 3.3 and the Frozen-flow Limit state the missing fluctuation mixing (6–9% of tip speed), no eddy diffusivity in the laminar cases, and averaging over 4 after 4 revolutions at scale and 8 after 8 in the lab and 10 L laminar cases |
| M10 | **Fixed** | One criterion everywhere: mean ≤ 90 °C and hottest cell < 100 °C (Table 1, Section 4.6, Figure 8c, live figure). "Boiled" is gone, and "100 °C is a marker, not boiling" is stated. The 109.1 against 134.5 °C comparison is reported, with why the largest-excess rule is used |
| M11 | **Fixed** | Rendered figures checked against their alt text. Figure 7 shows three panels, slow feeds close to the line and the fast feed far below. Figure 9 has heat ×2 largest and k smallest. Figure 8 alt text is correct. The Limits Jacket bullet matches Section 4.7 |
| M12 | **Partly (as intended)** | ISSUE = 0 placeholder, set in one place (`paper_issue.py` reads it). PDF, page, estimator and zip all show "Issue 0". The old issue-55 PDF has been removed. The real number must be set before publication, then the PDF, page, estimator, zip and cover rebuilt. The JSON, sitemap and insights currently list the paper; do not publish while it shows Issue 0 |
| M13 | **Fixed** | Screenshots `shots/v2_gox_all_390.png` and `shots/v2_gox_all_1280.png` |

**Minors**

| ID | Status | Note |
|---|---|---|
| m1 | Fixed | Now reads "whole charge at once" |
| m2 | Fixed | 3.6 everywhere |
| m3 | Fixed | Cross-reference now points to 4.7 |
| m4 | Fixed | Re 578 laminar; SST range 1,246–10,740; lab 100 rpm settles |
| m5 | Fixed | "digitized" and "oxidized"; no -ise forms left |
| m6 | Fixed | 129 used and stated, 133 noted as the average |
| m7 | **Partly** | See "verify_numbers audit" below |
| m8 | Fixed | The paper calls it "a rule set beforehand, not an audited pre-registration", and STATUS records CENTRAL and admits the clock times were guesses. This is honest. The README still says "a pass band set before the comparison"; align it with the paper's wording (minor) |
| m9 | Fixed | Zip rebuilt and in sync |
| m10 | **Partly** | Averaging explained (8+8, 32 snapshots). STATUS says "the empty pimple restarts were the end-time tolerance bug, fixed in pimple.py", but `pimple.run` is unchanged: the same `cur >= target - 1e-3*rev` guard and no stop when a restart makes no progress. Either add a no-progress break or correct the STATUS note. Results are unaffected |
| m11 | **Partly** | Figure 6a now marks laminar points as open markers, and the label overlap is fixed. Figure 6b still has "3×10¹, 2×10¹…" tick labels, and the two "Batch balance" legend entries (50 and 200 cP) use the same blue circle |
| m12 | Fixed | Table 1 criterion now matches |
| m13 | Fixed | "Working volumes… the shaft takes about 1%" |
| m14 | Fixed | Le quoted precisely |
| m15 | Fixed | Dimiev & Tour removed (no mentions anywhere) |

### verify_numbers audit of hand-typed numbers: partly sound

- **What it does.** The new section 6 pulls every numeral out of `BODY_T` and `ABSTRACT_T` (placeholders, citations and equations stripped) and requires each to appear in an allowlist with a source label. It recomputes only six of them: three trace values, about 36 min, about 108 °C, and 1.0–1.8.
- **Why it is only partly sound:**
  - It checks that a token is on the list, not that it is right in its context. Common tokens like 1.0, 2, 8, 16, 30 and 50 pass anywhere.
  - It does not scan the paragraph functions (`_lakhe`, `_model`, `_scale`, `_hold`, `_quench`, `_sens`, `_concl`). These hold hand-typed numbers that are not audited: 460 and 463 g; 30–50%; 25–35%; 117 + 129 = 246; the 40 s and 65 s windows; fraction 0.6.
  - It does not scan the live figure or the estimator text.
- **Values by hand.** I checked the unaudited values myself and they are correct or reasonable: 460 g is Lakhe's acid mass; 463 g is the model's m·cp/cp; 10.5/7 = 1.50 and 20.7/16 = 1.29; 676/876 to 676/1,017 gives 23–34% (the text's "about 25–35%" is fine); the windows are 40 and 65 s.
- **Fix.** Extend the scan to the paragraph-function string literals and turn the allowlist into checks of value against source where possible.

### New issues introduced by the fixes

- **N1 (minor, must fix): Lakhe reference initial.** The expanded Lakhe reference gives the fifth author as "Majumder, **S.**". Crossref gives "Majumder, Mainak", so it should be "Majumder, M." (`paper_v106_gocfd.py` REFS `lakhe`; it carries into the page and PDF).
- **N2 (minor): live figure 1× scenario.** The "Lakhe recipe, 10 °C start" scenario shows minute-scale feed rates (for example 459 g/min at 100 L) with "(below 55 °C)" and only the general "heats failed part of the calibration" note. Add "feeds of a few minutes or less are outside the range where Eq. (2) was checked (Section 4.5)". Optionally add "what-if" to the quench-view note too.
- **N3 (minor): step-A variant provenance.** `lumped_stepA_variants.json` is shipped as an input file, but no shipped script writes it, so the clean unzip cannot regenerate it. My independent code reproduces the values. Add the two variant runs to `lumped.py`, or note the inputs (UA 0.2 W/K, air at 26.1 °C; bath at 26.1 °C with UA 1 W/K) in the README.

### Operating-procedure scan

I read the full text, captions, Tables 4–6, the live-figure readouts and notes, the estimator output and the README.

- Every time or rate is labelled as a what-if, with calorimetry and a hazard review stated first.
- Fast 1× feeds are bracketed in Table 4 and flagged by the estimator.
- The "What It Means for the Plant" points are conditional and end with calorimetry, accumulation measurement and a hazard review.

Nothing reads as an operating procedure without caveats, apart from the live figure's 1× scenario (N2), which still carries a general what-if note.

### Confirmation verdict

Both blockers are fixed; B1 was confirmed by two independent CFD reruns. 12 of 13 majors are fixed and M12 is a deliberate placeholder. 11 of 15 minors are fixed and 3 are partly fixed (m7, m10, m11). There are three new minors (N1 to N3).

**PASS, on two conditions:**
1. Set the real issue number and rebuild the PDF, page, estimator, zip and cover before publishing. The paper must not go live as "Issue 0".
2. Correct the Lakhe author initial (N1).

The other partial and new minor items (m7, m10, m11, N2, N3) should be fixed, but they do not block publication.
