# Red-team review: "From CFD to a Digital Twin: Can One Thermocouple Find the Hidden Hot Spot in a Graphene Oxide Reactor?"

Draft, Chmltech Online Journal Vol. 106, Issue 0 (placeholder). Reviewer: independent red team, 23 Dec 2026.
Worktree /home/claude/cw-dt (read-only except this report). Nothing was edited, committed or published.

## Overall: CONDITIONAL PASS. No blockers; the 9 MAJOR findings must be fixed before release.

The verdict (P1 pass, P2 to P5 fail, headline does not hold) is stated correctly and the same way in the title (a question),
abstract, Section 3.4, Table 5, conclusions, README and RESULTS.md. Every number I checked matches results.json. verify_numbers.py
gives 0 failures in the worktree and again from a clean unzip. The appendix script reproduces the paper's twin numbers
(F1 0.27, H3 0.37, F2 0.40, S1 5.34 K, and the S1 multiplier path quoted in Section 3.6). All 26 DOIs resolve, and their
Crossref metadata (authors, year, volume, pages) matches the reference list. The live figure loads at 1280 and 390 px
with no console errors, no failed requests and no horizontal scroll. It cycles through the batches by itself, keeps
animating after a batch is picked, and has a "Compare all" view.

What needs fixing is mostly interpretation and disclosure, not arithmetic:
- Two figure cross-references are swapped.
- The heat multipliers are borrowed from a different heat in the companion paper.
- The location claim in the conclusions is worse than a constant guess would do.
- The P2 failure is blamed only on the mixing batches.
- The pre-registration and model-selection timeline is stated more firmly than the files can support.

Counts: BLOCKER 0, MAJOR 9, MINOR 19.

## Checks run (evidence)

- `python3 verify_numbers.py` (worktree) and `python3 -I verify_numbers.py` (clean unzip of the 7.2 MB zip into /tmp/zz): 0 failures, 15 s.
- `python3 -I gocfdtwin_appendix.py demo_signals_{F2,S1}.csv`: 5 s each. Against truth_compact: F2 RMS 0.40 K (paper 0.40), S1 5.34 K (paper 5.34).
  The S1 heat, UA and coolant multipliers at 540 s, 720 s and 1800 s match the "about 0.6 / 0.8 / 5 / 0.6" statements in Section 3.6.
- Independent recomputation from results.json and truth_compact:
  - P2 pooled coverage 0.691 (check passes).
  - P5 ratios: HS, H3, M1 and S1 pass; four batches sit at 0.52 to 0.58.
  - r–z location: pooled 35% (check passes).
  - Constant-guess baseline for location: 76% (new; see MAJOR 3).
- Live-figure data (gtw.html JSON): RMS of the twin against the hottest zone is F2 0.40, H3 0.37, C1 0.09, M1 2.77, S1 5.31, N0 0.04 K.
  These agree with Table 4 (S1 5.31 against 5.34, because the live data are thinned). Event times are identical.
- Crossref lookups for all 26 DOIs: all resolve, none show a retraction or update.
  - The OpenFOAM, jpost and i24 URLs return 200.
  - The companion-paper URL returns 404 (not yet published).
- Playwright (Chromium) at 1280 and 390 px:
  - No console errors or warnings, no 4xx/5xx responses, scrollWidth equals the viewport width.
  - Idle cycling seen: F2 (0 s), H3 (22 s), C1 (44 s), M1 (66 s).
  - After clicking M1, then S1, the canvas and chart hashes kept changing.
  - The "Compare all" tab exists and animates.
- PDF: 29 pages. Figures and tables are full width. Location reads "Vancouver, BC, Canada". No "Drawn by the author". Equations are LaTeX (`\[...\]`, j-tex).
- Spelling: Canadian (colour, modelled, litre); no -ise forms found.

## Findings

### MAJOR

**M1. Figure 8 and Figure 9 cross-references are swapped, and the sensor results are cited to a figure that does not show them.**
- Where: paper_v106_gocfdtwin.py:537 ("With sensor trouble (Figure 9)") and :559 ("Holding the filter fixed and moving the thermocouple (Figure 8)"). The figures are placed at :397 (fig9-robustness) and :403 (fig8-layout).
- Evidence: the figures are numbered in order of appearance. The robustness bars render as "Figure 8" and the layout map as "Figure 9" (HTML; PDF pp. 21–22). So Section 3.8's "(Figure 8)" points at the robustness bars, and Section 3.7's "(Figure 9)" points at the layout map. Neither figure shows the drift or loss runs.
- Fix: either rename the files and IDs so that their order matches their numbers, or swap the two hard-coded references. Drop "(Figure 9)" from the sensor sentence, or add the drift and loss bars to the robustness figure.

**M2. The heat multipliers 3.78, 6.16 and 11.11 belong to a different heat in the companion paper.**
- Where: :283 ("the factors that the companion paper's calibration implied for the Mn(VII)–graphite step") and :417 (Limits, "The heat multipliers bracket the companion paper's calibration, which the published heats failed").
- Evidence:
  - In the companion paper these are multiples of Lakhe's 129 kJ/mol oxidation (hold-step) heat (gocfd lumped_le2023.json, "B_heat_multiple_of_Lakhe_129kJ_at_UA_0.5/1.0/2.0"), released over hours.
  - The twin multiplies the feed heat ΔH = 125.3 kJ/mol (dH_feed: heat of solution plus the reaction at 10 °C) by them. That gives feed heats of 474 to 1,392 kJ/mol, for which the companion paper gives no support.
  - In the companion paper the dissolution step did not fail by a large factor; it passed with an assumed bath.
- Fix: state plainly that the multipliers are fault magnitudes borrowed from the hold-step calibration and applied to the feed heat as a stress test, not values the calibration implies for the feed. Rewrite the Heats limit to match.

**M3. The location conclusion over-claims. The twin places the hottest zone worse than a constant guess.**
- Where: :609–610 (conclusions: "the hot region was placed in depth, and less reliably in radius, but not round the vessel") and :452–456 (`_rule`).
- Evidence:
  - loc_z = 1.00 in every batch, but the true hottest zone is in the top third in every scored sample. A fixed "top third" guess also scores 100%, so the depth result carries no information.
  - On radius and depth together, the twin scores 35% (pooled over P3 samples).
  - A constant guess of "outer radial bin, top third" scores 76% on the same 3,093 samples, computed from truth_compact Zm with volume weights. By batch: H1 96%, H2 92%, C1 100%, M1 25%, S1 60%.
  - In the 50 cP batches the twin puts the hottest zone in the inner bin (near the feed radius, 0.30T), while the CFD's hottest zone is in the outer bin near the anchor arms. C1 scores 0% and H1 4%.
  - P3's sector part is chance (25%): the true hottest sector cycles almost uniformly (for example 87/87/86/85 samples in H1).
- Fix:
  - Report the constant-guess baseline next to P3.
  - Replace the bullet with something like: "the twin did not locate the hot region: depth was trivially right, and on radius it was worse than a fixed guess (35% against 76%)".
  - Add a sentence on why the ring model puts heat at the feed radius under near-identical flow; this is a model-form finding.

**M4. The P2 failure is blamed only on the mixing-fault batches.**
- Where: :457–460 (`_rule`: "P2 failed because the band is too narrow where the model is wrong: in the thickened and slowed batches…").
- Evidence:
  - Coverage in the 50 cP batches: H3 71%, F2 69%, HS 46%. Two of these are event batches, where the band matters most.
  - Pooled without M1 and S1, coverage is 84.8%. So the pooled shortfall comes from M1 and S1, but the band also under-covers in half of the batches where the model is nearly exact.
  - With the wrong dissolution time constant, coverage falls to 5–47% in every batch. This is not reported.
- Fix: add the per-batch coverage, the wrong-τ coverage and one sentence saying the band also misses during fast transients (HS step, end of feed) with the model-error noise chosen beforehand.

**M5. Pre-registration timing is stated more firmly than the record supports.**
- Where: :271 ("The pass rule was written before any run"), :317 ("The rule, written before any run"), :309 ("every noise level was set before the runs").
- Evidence:
  - The rule exists only as text in STATUS.md. That file was last modified at 22:04 and has no hash or commit.
  - Its clock times do not match the file mtimes. STATUS says "21:20 devstudy complete", but study_dev.json and devstudy_d1.log are dated 20:34:59. STATUS says "23:10 DONE", but STATUS.md itself is dated 22:04.
  - Only the measurement noises (0.1 K + 0.5 K, jacket 0.1 K, lag 10 s) appear in the pre-registered design. The process-noise values (0.05 K/√s; 0.01, 0.002 and 0.01 per √s; m0 1 ± 3; u0 and c0 1 ± 0.3) do not.
  - twin.py was last edited at 20:08, after truth runs had started (plant.py and batches.py 19:48–19:50) and after the first 24-zone S1 test.
  - Supporting evidence: summarise.py, which holds the coded rule including the P4 "never alarms fails" reading, is dated 20:14, before the first scored estimate (est/main_N0.json, 20:34).
- Fix: use the companion paper's wording ("the working files record this, but their timestamps cannot prove the order, so it is reported as a rule set beforehand, not as an audited pre-registration"). Say which noise levels were in the written design and which were set in code before the scored estimator runs. Correct the STATUS.md timeline. For future papers, commit or hash the rule before any run.

**M6. Model selection: the development batches use the test flows, the rule's timing is not documented, and scored runs started before selection was complete.**
- Where: :271, :301, :341 ("the rule for choosing was then set before the development batches D1 and D3 were run").
- Evidence:
  - D1, D2 and D3 use exactly flows A, C and B, the same frozen flows as the scored batches. Only the heat and feed time differ (D1 is ×6.16 with a 20-min feed, close to F2 and H2). The selection is therefore tuned to the test flows.
  - The "lowest mean of the hottest zone, ≤ 300 zones" rule appears only in devstudy.py's docstring (mtime 20:10:27) and summarise.py (20:14). devstudy.log, which already holds D2 and D3, is dated 20:10:39. Nothing shows the rule predates the D3 results.
  - The scored main study was run with ring2x1 before D1 had finished: main_N0.json and study_dev.json/devstudy_d1.log are both dated 20:34:59, and STATUS (20:45) says main started while "D1 pending".
  - Twelve constructions were compared on three batches. The coarser 280-ring model beat the native 560-ring model (0.86 against 1.15 K mean), which suggests selection noise. This is not discussed.
  - The S1 trigger is disclosed (good).
- Fix:
  - Say the development batches share the scored batches' flows.
  - Replace "set before D1 and D3 were run" with what the files show.
  - Disclose that the scored runs began before D1 was complete.
  - Add a line on why 280 beat 560 and on the risk of selection among 12 variants.

**M7. Inverse crime: the plant and the twin share almost everything. The Limits section understates this, and the abstract states the 50 cP accuracy without the caveat.**
- Where: :415 (Limits, simulated plant) and the abstract at :624.
- Evidence: besides the frozen flows, jacket correlation and dissolution model that are disclosed, the twin also shares:
  - exactly the plant's fault parameterization (the m multiplies ΔH exactly as the plant's "mult" does; c is the plant's coolant factor);
  - the plant's ρ, c_p, ΔH, Mj, ṁc_p and feed-zone location (twin.py:114–119 uses r 0.25–0.35T, top 0.1T, the plant's zone);
  - a uniform 10 °C start;
  - the same probe lag (TAU_PROBE) and noise SD as the filter's R.
  - The only model-form tests are M1 (twin flow A against true flow B), S1 before 10 min, wrong τ (P5 fails, coverage 5–47%) and the 10 L batch (bias +0.45 K, coverage 4%). All four show bias and an overconfident band.
- Fix: list the shared items explicitly in Limits. In the abstract, after "accurate to 0.09–1.05 K", add "where the twin's flow, heats and fault structure match the plant exactly".

**M8. P4 explanation omits that the twin's target never reached 55 °C in M1.**
- Where: :616 (p4_why: "in M1 the twin never crossed 55 °C although the hottest cell did") and :490–492.
- Evidence:
  - In M1 the true hottest zone peaked at 53.3 °C (results.json main.M1.truth.hot_zone_peak), so even a perfect zone estimator would not alarm. The thermocouple and the batch balance never alarmed either.
  - The "never alarms = fail" reading comes from the code (summarise.py, dated before the results). Under the plain reading of the pre-registered text ("no later than both"), M1 is a three-way "never", and P4 would turn on the false-alarm part.
  - In S1, P4 counts as a pass although the twin alarmed 11.0 min after the event, because both baselines never alarmed.
  - In every event batch the twin alarmed after the event (0.8 to 11.0 min).
- Fix: say that M1's zone target stayed below 55 °C, so P4 fails by the zone-against-cell mismatch built into the rule. State the alternative reading. Note that all twin alarms came after the event.

**M9. The model-error noise barely changes the band; the text says it "mainly widens the band".**
- Where: :526–527 (`_robust`).
- Evidence: coverage is 69.1% with the noise and 67.7% without, and the RMS is unchanged. The noise does almost nothing at the level chosen. This bears on the Yoshida comparison the literature check flagged (process noise rescued their filter).
- Fix: "the model-error noise chosen beforehand had almost no effect (coverage 69% against 68%); it was too small to represent the model-form error seen in M1, S1 and with the wrong kinetics."

### MINOR

1. :196 (Table 4): N0's "Uncorrected rings" prints "0.0" (f(·,1) of 0.03), which reads as a perfect baseline next to a ratio of 1.33. Print 2 decimals in that column, or "0.03".
2. :580 (runtime): 24 zones prints "0.1 ms" (true value 0.125) next to "0.11 ms" for the 1-zone filter, so the 24-zone filter looks faster. Use the same 2 decimals: 0.13 ms.
3. :622 (abstract): "a model that keeps the CFD grid's resolution … (280 rings) did not [mix heat out too fast]". It halves the radial resolution, and in M1 and S1 the paper itself says it still mixes the surface layer down too fast; on D2 it gave 26.5 K stratification against 29.7 K. Soften to "did so much less".
4. :341 against Figure 3b: the text gives the 24-zone end-of-feed spread as 2.4 K (face-flow model, zones24_flux_gross), but panel (b) shows the 1.5 s tracer model (6.2 K spread). Use the same model in both, or name both.
5. :285 (Table 1 note): U is attributed to "[@jpost]". In the companion paper the anchor correlation is Uhl and Voznick via Perry's handbook ([@perry]); jpost supplies the wall and jacket resistances. Cite as the companion paper does.
6. :277: "τ = 60 s … [@lakhe]" reads as if Lakhe reported τ. The companion paper says the dissolution time constant is "assumed (not reported)". Move the citation after ΔH and say τ is assumed.
7. :281 and :303 (equations):
   - c is both the coolant multiplier and part of c_j and c_p. Mj in the text is already a heat capacity (kJ/K), but Eq. (1) writes M_j c_j.
   - Eq. (2) evaluates the sources at T_k and s_k. The code (twin.py:221–229, appendix :45–54) evaluates them after transport (operator splitting), and the oxidant update clips at zero.
   - F f/V is element-wise and not defined.
   - The twin's jacket equation is not shown.
   - Fix: rename the coolant multiplier (for example κ), write T* = e^{LΔt}T_k and use it in the sources, and add the twin's jacket row.
8. twin.py:53 against :84: the docstring says excursion = √2·u′·P/(2π) compared with the zone size, but the code uses 2√2·u′·P/(2π)/size, which is excursion over half the size. The paper (:299) says "compared with the ring size". Either the factor 2 is a design choice that belongs in the paper, or it is a bug. Reconcile.
9. Table 7 and :508: the C1 coolant multiplier ends at −0.01 ± 0.06, which is not physical. The filter clips m at 0 but not c. Say so, or clip c at 0.
10. The false-alarm test (P4 part 2, Section 3.5) has no power. The highest non-event zone peak is 45.5 °C (H2), 9.5 K below 55 °C, against a band of about ±0.4 K. "0 false alarms in 120 runs" says nothing about specificity. Say so.
11. :565–573 and :420: the pre-registered design had two 10 L checks (N0_10, F2_10). N0_10 was dropped for cost (STATUS.md), but Limits says "the 10 L runs are checks". Disclose that only F2_10 was run, and mention its 4% coverage in the conclusions.
12. :586–588 ("it saw a heat fault minutes before the thermocouple did"): true for H3 (4.2 min before the thermocouple), but the twin still alarmed after the event in every case. Add "though still after the hottest cell passed the line".
13. Figure 1 (fig1-concept.svg; PDF p. 5): the four dashed connectors converge on the EKF box with overlapping arrowheads. The top two land at the box's top-left corner (a corner-arrowhead violation). Spread the entry points along the left edge (for example the four quarter-points) so that each arrowhead sits mid-edge and each dashed line ends at its arrowhead's base midpoint. The vessel's liquid is a flat fill with no flow indication; this is acceptable for a concept sketch, but a faint circulation loop would match the house rule.
14. Figure 4 legend says "lumped filter" and "batch balance"; the text and caption say "well-mixed filter". Use one term.
15. Live figure (gtw.js):
    - The "Compare all" error chart has no tick labels on "fraction of the batch".
    - The dashed 55 °C line in the batch chart has no label. Label it "55 °C: scoring line, not a limit".
    - The live figure and the SEO description (:633; og:description) never state the outcome. Consider "…A test against a rule set before the runs: the claim did not hold" in the meta description, and the verdict in the Compare-all note.
16. Page metadata: article:published_time and article:modified_time are "2026-11-09", while citation_publication_date is 2026/12/24 and JSON-LD says 2026-12-24. 2026-11-09 is the date of the unrelated post "digital-twins-in-chemical-process-plants…", so the meta was probably carried over from it. Rerun content/gen/seo_pass.py after integration and check.
17. Companion-paper reference (:74–77): rendered as "(forthcoming)" with a link that currently returns 404. The TODO is clear in the source (GO_ISSUE, docstring) but not on the page. This is fine for a draft; do not release before the companion paper is live, or drop the link until it is.
18. Zip contents: STATUS.md ships with internal build notes (worktree paths /home/claude/…, "fork agent", "COMMIT LIST/KEEP OUT", a /mnt/user-data review-PDF path). Ship a cleaned PREREGISTRATION.md (rule, design, deviations, timestamps) instead. Also, the appendix's `if new["At"] is not tw.M["At"]` (gocfdtwin_appendix.py:70) is always true, because each NpzFile access returns a new array, so the 280×280 matrices are reloaded every step. This is harmless to the results but slow and misleading. Cache the models once.
19. Literature (compared with CFD_digital_twin_literature_check_V2.md):
    - All cited works exist and match their attributions.
    - Omitted, though the check names them as baselines: Ampelli & Maschio 2012 (three probes at different heights in a stirred reactor gave early warning when mixing was disrupted; the closest experimental analogue of the second-thermocouple result) and Rizzotto et al. 2018 (no single thermocouple position is best for every fault; recommends redundant sensors, which matches Section 3.8).
    - Consider also Mikhaylov 2021 (stirred-tank flow reconstruction from sparse sensors).
    - The Introduction (:269) gives no observability argument, although Harris 1980 and Serpas 2013 are cited. Add one sentence on why 285 states are estimable from two outputs (the ring temperatures are driven by the known feed through m; only m, u and c are effectively observed). Note that the identifiability claim, that heat and cooling faults were told apart, rests on one batch (C1).
    - Also: flow C (20 rpm, 200 cP, laminar) is new, but the solver, convergence and averaging are not reported; div_rel 2.9e-9 is in results.json only. Add one sentence. The initial prior m0 = 1 ± 3 "so that eleven is within reach" was set knowing the fault magnitudes; say so.

## Items checked and found sound

- **Verdict wording:**
  - The title asks the question.
  - Abstract, Section 3.4, Table 5 and Conclusions all give P1 passed (9/10, not N0), P2 failed (69%), P3 failed (25%), P4 failed (3 of 4 event batches; 0 false alarms in 20 seeds), P5 failed (4/10), and say the headline does not hold.
  - README and RESULTS.md agree.
- **Deviations disclosed:**
  - 24-zone to 280-ring change triggered by scored S1: yes.
  - Development batches never scored: yes.
  - Probe layout compared on scored batches, so "a finding to test": yes.
  - P4 code reading stated in Section 2.6: yes.
  - P3 fails "by construction": yes.
  - These need the additions in M3, M5, M6 and M8.
- **Numbers:**
  - Tables 2–7 and the in-text values match results.json.
  - Hard-coded qualitative statements were verified:
    - wrong-τ error stays below the thermocouple's in all 10 batches;
    - the twin beat the thermocouple and the lumped filter in 10 of 10;
    - the two-probe difference fired in 100 of 120 non-event runs and in no N0 run;
    - sector spread 0.07–0.46 K;
    - S1 under-estimate up to 7.2 K;
    - 10 L bias positive;
    - the layout error fell several-fold in M1 and S1.
- **Physics consistency with the companion paper:**
  - ρ 1,835 kg/m³ and c_p 1,458.7 J/kg·K (96% acid, Craig & Vinal, though not cited here; add [@craig]).
  - ΔH_feed 125.3 kJ/mol; 50 and 200 cP; 0.9T two-arm anchor; feed at r = 0.30T; 39.76 rpm from constant tip speed; τ = 60 s; 55 °C as a what-if or scoring line.
  - Laminar below Re of about 1,000 (flow C, Re 627) and SST for flow B (Re 1,246) are consistent.
  - The exception is M2. Also, M1's thickening at 10 min is faster than Park's "after an hour"; call it an accelerated fault.
- **Units and equations:**
  - Eq. (2) is dimensionally consistent: mΔH s/(ρc_p τ) gives K/s, and the wall term gives K/s.
  - Δt = 2 s and 285 states match the code. The noise values in Section 2.4 match twin.py:169 and the appendix.
- **Safety wording:**
  - "Not a safety basis" opens the Introduction and appears in the abstract, conclusions, code docstrings, the README and the live-figure note.
  - 55 °C is always called a scoring label, and the 2 K two-probe difference is said to carry "no information here".
  - The layout result is called "a finding to test". No operating limit is given.
- **Zip:**
  - Unzips cleanly into gocfdtwin/, with no .pyc, logs or truth/flows.
  - The README commands work as written; the appendix needs numpy only.
  - verify_numbers.py passes from the unzipped copy.
- **House style:**
  - Canadian spelling with -ize; Vancouver location; full-width figures and tables.
  - No "Drawn by the author"; LaTeX equations.
  - The companion-paper citation is marked TODO in the source (GO_ISSUE).

## Fixes log (builder, 23 Dec 2026)

Pass rule, verdict and CFD truth unchanged (P1 PASS 9/10; P2 FAIL 69.1%; P3 FAIL 25%; P4 FAIL; P5 FAIL 4/10; headline does not hold). summarise.py rerun (adds `location` and `coverage` blocks to results.json); all figures, page, PDF (29 pp) and zip rebuilt. build.py OK at 4,789 body words, 30 refs. The new text pushed the body past the 4,800-word limit, so Introduction, Method 2.1–2.4, 3.2, alarms, robustness, layout, Limits and conclusions were tightened; no result was dropped.

**Major**
- M1: Robustness is now Figure 8 (`fig8-robustness`, Section 3.7), with a new panel (b) showing the sensor runs (drift, loss, S1 no-switch). Layout is now Figure 9 (`fig9-layout`, Section 3.8). Text references, captions and alt text updated; old SVGs deleted.
- M2: The multipliers are described as stress-test fault sizes taken from the companion paper's hold-step calibration, with no support for the feed heat (Method 2.1 and Limits).
- M3: The location result is rewritten in 3.4 and the conclusions. Depth was trivially right (always the top third). On radius and depth together the twin was right 35% of the time against 76% for a constant guess (outer zone, top third); it beat the guess in M1 and S1 (77% and 83% against 25% and 60%). It put the hottest zone at the inner radius 84–100% of the time in thin-slurry batches.
- M4: The causes of the P2 failure are broken down: M1 24% and S1 0%, but also H3 71%, F2 69% and HS 46% during fast changes. Pooled coverage without M1 and S1 would be 84.8%; with wrong τ it is 5–47%.
- M5: "Pre-registered" is replaced throughout by "set beforehand", stated as not an audited pre-registration because timestamps cannot prove the order. Process noises are flagged as set in code, not written in the design, and m0 as chosen knowing the fault sizes.
- M6: Section 3.2 names the S1 trigger, the shared flows, the rule's undocumented timing, and that scored runs began before D1 was scored. The 280- versus 560-ring result (D1) is called unexplained. Both 24-zone spreads (face-flow and tracer) are named.
- M7: The abstract now says the 0.09–1.05 K accuracy holds "where the twin's flow, heats and fault structure match the plant exactly". Limits has an "inverse crime" bullet that lists everything the twin shares with the plant, and notes that every wrong-model test gave a biased estimate and an overconfident band.
- M8: New P4 explanation. In M1 the true hottest zone peaked at 53.3 °C, so even a perfect zone estimator would not have alarmed; the plain and coded readings of the rule are set side by side. S1 passed formally while the twin alarmed 11 min late.
- M9: Robustness now says the model-error noise had almost no effect (coverage 68% against 69%) and was too small to represent the model-form error. Wrong-τ coverage of 5–47% is stated.

**Minor**
1. Table 4 uncorrected rings column: 2 decimals.
2. Runtime: 24-zone figure at 2 decimals.
3. Abstract: "did so much less".
4. Both the face-flow and the tracer 24-zone spreads are named against Figure 3 (right panel).
5. U is credited to Uhl & Voznick via Perry [@perry] plus jpost.
6. τ is stated as assumed; the Lakhe citation is moved to ΔH; properties are cited to [@craig].
7. Equations:
   - Eq. (1) is rewritten with C_j, Ẇ and κ.
   - Eq. (2) is rewritten with T*, s* (operator splitting), max(0, …) and the twin's jacket row.
   - f_i, V_i and A_i are defined.
   - The coolant multiplier is renamed κ everywhere, including Table 7.
8. twin.py docstring reconciled: excursion compared with half the distance between ring centres, hence the factor 2. The paper text matches.
9. C1's κ of −0.01 is explained: κ is not clipped, so the value is zero within its band.
10. A sentence notes that the false-alarm test has no power (non-event peak 45.5 °C, 9.5 K below the line).
11. The dropped N0_10 is disclosed (Method and Limits). The conclusions give the single 10 L batch: 0.47 K against 1.73 K, with 4% coverage.
12. Added "though still after the hottest cell passed the line".
13. Figure 1: the dashed connectors enter the EKF box at the quarter points of its left edge, and faint circulation loops are added in the vessel.
14. "Well-mixed filter" is used in the legends of Figures 4, 6 and 8; the Figure 7 panel title now says κ.
15. Live figure:
    - Compare-all x ticks added (0–1).
    - 55 °C line labelled "55 °C: scoring line, not a limit".
    - The Compare-all note states the verdict.
    - The M1, S1 and N0 notes state their outcomes.
    - The meta and og:description now state the outcome.
16. PUBLISHED is set to 2026-12-23. citation_publication_date, JSON-LD and article:published/modified_time all read 2026-12-23. The article meta was corrected directly in the page; seo_pass.py derives the same value from the JSON-LD at integration.
17. Left as a release gate: the companion-paper link stays "(forthcoming)" and returns 404 until that paper is live. GO_ISSUE remains a TODO.
18. Zip: STATUS.md removed. A cleaned PREREGISTRATION.md is added (design, rule, six deviations, and the note that timestamps cannot prove order). README, evaluate.py and summarise.py now point to it. No internal paths appear in the zip. The appendix reads the npz once and caches a model per rpm, comparing by rpm; it still reproduces the study (verify_numbers H3 appendix check OK; demo run takes 3 s).
19. Literature:
    - Added Ampelli & Maschio 2012 and Rizzotto et al. 2018, cited in the Introduction and Section 3.8. Removed carfort, calderon, westerterp and vanleer to stay at 30 references. Mikhaylov 2021 was not added because of the cap.
    - Added the observability sentence citing Harris and Serpas, and the note that the identifiability claim rests on one coolant-loss batch.
    - Added a sentence on the flow C solver and averaging, with its divergence of 3 × 10⁻⁹.
    - Stated that m0 was chosen knowing the fault sizes.

**Checks after the fixes**
- verify_numbers: 0 failures in the worktree and from a clean unzip in /tmp.
- Playwright at 1280 and 390: no errors, no 404s, no horizontal scroll; the live figure is shown and animating.
- The standalone live figure was checked headless with no errors.
- Tracked __pycache__ reverted. Nothing committed.
- Also: STATUS.md has a note added that its clock times are unreliable.

## Confirmation pass (red team, 23 Dec 2026)

### Verdict: PASS with conditions

All 9 majors are fixed in substance. 17 of the 19 minors are fixed; minor 13 is only partly fixed, and minor 17 is a release gate by design.

The fixes introduced one new defect that matters: Eq. (2) is clipped in the PDF (N1 below). It must be fixed before release. The remaining new items are minor wording points.

Verdict, numbers and CFD truth are unchanged: P1 PASS 9/10; P2 FAIL 69%; P3 FAIL 25%; P4 FAIL; P5 FAIL 4/10; the headline does not hold. This is stated consistently in the title, abstract, Section 3.4, Table 5, conclusions (now including P5), the meta and og description, the live-figure Compare-all note, the S1, M1 and N0 notes, README, RESULTS.md and PREREGISTRATION.md.

### Re-run evidence

- **verify_numbers.py**: 0 failures in the worktree, and 0 failures from a clean unzip of the rebuilt zip (`/tmp/zz2`, `python3 -I`).
- **Appendix**: from the clean unzip, `gocfdtwin_appendix.py demo_signals_S1.csv` runs in 4.9 s. It gives S1 RMS 5.34 K against truth_compact and a final heat factor of 5.339, both as in the paper.
- **Zip contents**:
  - STATUS.md is gone and PREREGISTRATION.md is added. It is honest: "not an audited pre-registration", six deviations, "D1 was scored after the first scored results were seen".
  - No internal paths: no "/home/claude", "/mnt/user-data" or "fork agent".
- **PDF**: `/mnt/user-data/outputs/CFD_digital_twin_paper_draft_review_V2.pdf` is byte-identical to the worktree PDF (md5 5337…1cfc), 29 pages.
  - Figures are renumbered correctly. Robustness is Figure 8, with a new panel (b) for the sensor runs. Layout is Figure 9.
  - Text references match: "Figure 8, right" and "Figure 9".
- **Playwright** (post page at 1280 and 390 px, and the standalone live-figure HTML at 1280 and 390 px):
  - no console errors, no 4xx responses, no horizontal page scroll;
  - the live figure animates, cycles through the batches while idle, and keeps animating after a batch is picked;
  - "Compare all" is present, with x ticks 0–1;
  - the 55 °C line is labelled "55 °C: scoring line …";
  - the notes state the outcomes.
- **Equations on the web page**: KaTeX renders both equations. At 390 px, Eq. (2) (480 px wide) scrolls inside the `.katex-display` box, which has overflow-x set to auto, so nothing is lost on screen.
- **References**: 30 keys, none unused or undefined. carfort, calderon, westerterp and vanleer were removed cleanly; the van Leer limiter is no longer mentioned.
- **New references checked**:
  - Ampelli & Maschio 2012, DOI 10.3303/CET1226010: resolves to aidic.it/cet/12/26/010.pdf. The title matches (DOAJ record).
  - Rizzotto et al. 2018 (polimi PDF, 200): authors, title, journal, Vol. 6 Issue 1 and pp. 45–49 all match. Its conclusion supports both statements cited to it: CFD study, "no unique positioning … optimal to early-detect every runaway scenario", "redundant measurements".
  - Craig & Vinal 1940 (NIST PDF, 200): matches.
  - Perry's 9th edition (no URL): fine.
- **Numbers added by the fixes**, recomputed from `results.json` → `pass_rule.location`:
  - constant guess 76.2% against twin 35.4%;
  - top third 100%;
  - twin at the inner radius 84–100% in the thin-slurry batches;
  - M1 and S1: 77% and 83% against 25% and 60%;
  - coverage without M1 and S1: 84.8%;
  - wrong-τ coverage 5–47%;
  - sensor runs add 0.08–0.33 K in the thin-slurry batches;
  - runtime 0.13 ms;
  - M1 zone peak 53.3 °C;
  - false-alarm margin 9.5 K.

  All correct.

### Status of the original findings

| Finding | Status |
|---|---|
| M1 figure references | Fixed (renumbered; sensor panel added) |
| M2 heat multipliers | Fixed (Section 2.1 and Limits "Heats") |
| M3 location | Fixed (Section 3.4 and conclusions, with the constant-guess baseline and the inner-radius finding) |
| M4 P2 causes | Fixed |
| M5 pre-registration wording | Fixed; see N3 |
| M6 model selection | Fixed |
| M7 inverse crime | Fixed (abstract clause and Limits bullet) |
| M8 P4 explanation | Fixed |
| M9 model-error noise | Fixed |
| Minors 1–12, 14–16, 18, 19 | Fixed |
| Minor 13, Figure 1 | Partly fixed; see N4 |
| Minor 17, companion-paper link | Release gate, unchanged by design |

### New findings from the edits

**N1 (MAJOR, new): Eq. (2) is clipped on the right in the PDF.**
- Where: PDF page 6; also the V2 review PDF, which is the same file.
- Evidence: rendered at 200 dpi, the s-update ends at "max(0, s_i^* + ⋯". The F f_i/V_i − s_i^*/τ term and the closing brackets are cut off at the right edge of the equation box.
- Not affected: the web page, which scrolls.
- Fix (any one of):
  - split the second line so that the s-update is its own row in the aligned block;
  - or reduce the font size of display maths in the PDF;
  - or let the PDF wrap or scale long displays.

  Then re-render the PDF and check page 6.

**N2 (MINOR): "Thirty-six other positions were recorded" (paper module :296).** The main position (0.25T, 0.5H, 180°) is one of the 36 recorded, and Figure 9 shows "the 36 candidate thermocouple positions" including it. Drop "other", or say "36 positions, including the main one".

**N3 (MINOR): a timing claim and a caption still overstate.**
- Section 2.4 (:310) says the process noises were "set in code before any scored run". twin.py was edited after truth runs started, and after the first 24-zone filter test on scored batch S1 (PREREGISTRATION.md, deviations 1 and 3). Write "before the scored runs of the final twin", or "before the scored study".
- The Table 5 caption (:366) still says "The rule set before the runs". Use "set beforehand", like the rest of the paper.
- The module docstring (:8) says "written before the runs". It is internal, but make it consistent.

**N4 (MINOR, carried over from minor 13): Figure 1 arrowheads.** The dashed connectors now aim at the left edge of the EKF box. However, the top arrowhead still sits at the box's top-left corner, and the four arrowheads overlap one another (PDF page 5, around y = 385–460 px at 200 dpi). Space the four entry points evenly over the middle 60–70% of the left edge so that no arrowhead touches a corner or another arrowhead. The circulation ellipses in the vessel are an acceptable nod to flow.

**N5 (MINOR): raw subscripts in the prose.**
- Section 2.1 shows "C_j = 104 kJ/K".
- Section 2.3 shows "f_i the share of the feed zone in ring i, V_i and A_i its volume …".
- Both appear as literal underscores on the page and in the PDF.
- Fix: use inline maths or Unicode/HTML subscripts (C<sub>j</sub>, f<sub>i</sub>, V<sub>i</sub>, A<sub>i</sub>).

**N6 (MINOR): panel references.** "(Figure 3, right)" and "(Figure 8, right)" sit beside captions that label the panels (a) and (b). Use "Figure 3b" and "Figure 8b".

**N7 (MINOR): abstract clause placement.** "accurate to 0.09–1.05 K RMS, where the twin's flow, heats and fault structure match the plant exactly, against 2.2–6.4 K for the thermocouple" separates the comparison from its number. Suggested: "accurate to 0.09–1.05 K RMS against 2.2–6.4 K for the thermocouple, where the twin's flow, heats and fault structure match the plant exactly".

### Not lost in the trimming

These caveats survived the cuts to stay under the word limit:
- "not a safety basis" (Introduction, abstract, conclusions, code, live figure);
- 55 °C called a scoring label;
- the layout result called "a finding to test";
- the S1 trigger;
- the shared development flows;
- the order of D1 against the scored runs;
- the P4 zone-against-cell mismatch;
- the inverse-crime list;
- the single 10 L batch with 4% coverage;
- "once it blamed the wrong cause".

### Release conditions

1. Fix N1, rebuild the PDF and the V2 review copy, and check page 6.
2. Set ISSUE and GO_ISSUE, and do not release before the companion paper is live (its link returns 404 until then).
3. N2–N7 are recommended before release; none changes a result.

## Fixes log, confirmation pass (builder, 23 Dec 2026)

Verdict, numbers and CFD truth are unchanged. The build is OK at 4,789 words and 30 references.

To stay under the word limit, three sentences were cut:
- "where a dip pipe would clear the anchor"
- the thermocouple-reads-the-mean clause in 3.1
- "Every batch runs ten minutes past the feed"

| Item | Fix |
|---|---|
| N1 | Eq. (2): the s-update is now its own row in the aligned block. Page 6 was rendered at 200 dpi and checked: the whole equation fits inside its box. |
| N2 | Now reads "Thirty-six positions, including the main one". |
| N3 | Section 2.4 now says the process noises were "set in code before the scored study of the final twin (twin.py had been edited after the first, failed test on S1)". The Table 5 caption and the module docstring now say "set beforehand". |
| N4 | Figure 1: the dashed connectors end in a short horizontal run with smaller arrowheads, evenly spaced over the middle of the EKF box's left edge. Tips sit on the visible box edge; no head touches a corner or another head. The ring→EKF and EKF→output arrows were also moved to end on the visible edges. Checked on PDF page 5. |
| N5 | C<sub>j</sub>, f<sub>i</sub>, V<sub>i</sub> and A<sub>i</sub> now use HTML subscripts (italic); **L** is bold. Raw underscores remain only inside the TeX equations. |
| N6 | References now read "Figure 3b" and "Figure 8b". Plain "Figure 3" and "Figure 8" mentions were added so the house check still finds every figure referred to. |
| N7 | The abstract now reads "0.09–1.05 K RMS against 2.2–6.4 K for the thermocouple, where the twin's flow, heats and fault structure match the plant exactly". |
| Also | Fixed a garbled sentence in 2.3 ("The chosen model, 280 rings, excursion, has 280 rings") left by the dev_chosen label. |

Checks:
- verify_numbers: 0 failures in the worktree and from a clean unzip.
- Playwright at 1280 and 390: no errors, no 404s, no horizontal scroll; the live figure animates.
- The live figure was not changed in this pass, so no V2 standalone was made.
- Tracked __pycache__ reverted. Nothing committed.
- Review copy: CFD_digital_twin_paper_draft_review_V3.pdf.
