# gocfdtwin build status (resume from here after a restart)
Builder: fork agent. Worktree /home/claude/cw-dt, branch journal-cfd-digital-twin. Nothing committed.
Inputs read-only: /home/claude/cw-go/content/journal/proc/models/gocfd (cases_go symlink -> its cases/).
Paper module (to write): content/journal/proc/paper_v106_gocfdtwin.py, ISSUE = 0. GO paper cited as Issue [forthcoming] (TODO).

## Design (fixed 23 Dec, before any truth run)
- Virtual plant: src/plant.c (GO solver + jacket state with coolant flow/holdup, restart segments, lab-fixed probes,
  lab-frame aggregates 12 sectors x native r,z every 5 s). plant.py, batches.py -> truth/<name>.npz.
- 100 L main vessel; flows v100 40 rpm 50 cP sst (A), 40 rpm 200 cP sst (B), 20 rpm 200 cP laminar (S, new OpenFOAM run,
  cases/, flow_slow.log). 10 L checks on v10 86 rpm 50 cP sst. Feed at theta_lab = 15 deg (sector 0 centred on it).
- Batches (batches.py): N0, H1 (x3.78), H2 (x6.16), H3 (x11.11), F1 (x3.78, 15-min feed), F2 (x6.16, 15-min feed),
  HS (x1 -> x6.16 at 600 s), C1 (x3.78, coolant lost at 600 s), M1 (x6.16, 50 -> 200 cP at 600 s),
  S1 (x6.16, 200 cP, 40 -> 20 rpm at 600 s), N0_10, F2_10.
- Twin: lab-frame compartment model from revolution-averaged gross face flows (automatic, no fitting to temperatures),
  main zoning 2 r x 3 z x 4 sectors = 24 zones; EKF states zone T, zone undissolved oxidant, jacket T, probe lag,
  + heat multiplier, UA multiplier, coolant multiplier (random walks). Inputs: one probe, jacket in/out T, feed rate,
  stirrer speed (selects the model: 40 rpm -> model from field A, 20 rpm -> field S). Viscosity unknown to the twin.
  Noise covariances set a priori: probe 0.1 K noise + 0.5 K representativeness; jacket outlet 0.1 K; probe lag 10 s.
- Main probe (fixed a priori): r = 0.25T, z = 0.5H, 180 deg from the feed.
- Event: true hottest CELL > 55 C (the GO paper's what-if line; a scoring label, not an alarm setting).

## Pre-registered pass rule (written 23 Dec before any truth run or estimator result)
Target: hottest 24-zone (lab-frame) mean temperature. Scoring window t >= 120 s. All 10 100-L batches are test batches
(nothing is fitted to the truth temperatures).
- P1 accuracy: EKF (model-error noise on) time-RMS error <= 0.5 x best baseline (probe; bulk heat balance;
  uncorrected compartment model) in >= 8 of 10 batches.
- P2 coverage: the 95 % band contains the true hottest-zone temperature in >= 80 % of pooled samples.
- P3 location: EKF hottest zone in the same 90-deg sector AND same axial third as the true hottest zone in >= 70 % of
  samples where the true hottest-zone excess over the volume mean is > 1 K.
- P4 events: in each event batch the EKF alarm (estimate > 55 C) comes no later than both the probe alarm and the
  bulk-balance alarm; on non-event batches, over 20 noise seeds, at most 1 false alarm in total.
- P5 robustness: with wrong kinetics (tau 10 s assumed, truth 60 s) and model-error noise on, P1 holds in >= 6 of 10.
The headline claim ("one thermocouple can find the hidden hot spot") holds only if P1-P4 all pass.
Without model-error noise: reported, no pass/fail.

## Progress
- plant.c built and tested (40 s two-segment run, 0.3x real time at 100 L).
- Added before results (23 Dec 19:45): Chen-style local-minus-bulk alarm = second probe at r 0.25T, z 0.85H, 0 deg (near
  the feed) minus the main probe > 2 K (difference fixed a priori), reported in the alarm table only (uses 2 probes).
  Extra reported baselines (not in the pass rule's "best baseline"): lumped (one-zone) EKF estimating heat, UA, coolant.
- twin.py (compartment build + EKF, expm transition, 0.8 ms per 1-s update for 24 zones), evaluate.py written.
- truth queues: q1 (N0 H3 F2 C1 M1 H2 HS H1 F1) truth_q1.log; q2 (S1 F2_10 N0_10) truth_q2.log. Slow flow done.
- 20:05 FINDING (structural check, structcheck.py, on test batch S1 with TRUE parameters): the gross-flow compartment
  model over-mixes vertically (end stratification 0.6 K model vs 5.2 K truth; hottest-zone bias -10 K). First EKF test
  on S1: EKF tracks the probe, hottest-zone RMS 15.4 K, coverage 0 (FAIL-type behaviour). Decision: choose the
  compartment construction (gross vs net azimuthal-mean flows, etc.) on separate DEVELOPMENT batches D1 (A, x6.16,
  20-min feed), D2 (S, x3.78, 15-min feed), D3 (B, x3.78, 15-min feed) -> truth_q3.log; never scored. Pass rule unchanged.
  Report honestly in the paper that the first construction was found to over-mix on a test batch.
- 20:30 MODEL DEVELOPMENT (all choices on D2 so far; D1/D3 to confirm). Structural open-loop check with TRUE params
  (structcheck.py target z24, D2 = 20 rpm laminar, strongly stratified: top-bottom 30 K at feed end):
  flux z24 gross 13.6 K rms hottest zone; flux net 13.3; tracer z24 lag 1.5 s 11.3; lag 4.5 s 7.6; response-aligned
  bands 8x4 (tracer) 11.0/11.6; NATIVE r-z rings (560 rings, axisymmetric, face-flux rule) net 4.2, gross 3.1,
  phys 2.4 (zones 1.3 K). Coarsened rings (2x2) 6.0, (1x2) 6.0 -> axial resolution matters.
  Conclusion so far: coarse compartments over-mix (Markov/zone-averaging error); the twin must keep the CFD grid's
  r-z resolution. Twin now = axisymmetric ring model ('ring', exchange 'phys'), At = expm(L*1 s); oxidant s
  propagated as a known input (no unknowns), EKF state = 560 T + Tj + Tp + m,u,c. Scoring maps rings -> z24 zones.
  Lab-frame truth is nearly axisymmetric (z24 sector spread ~1-2 K at the same r-z), so the twin has no sectors;
  P3's sector part is then decided by ties (report honestly).
- evaluate.run_twin: zoning default 'ring'; returns z24-mapped hottest (hot, hot_sd, hot_zone) and own hottest ring
  (own_hot, own_sd, own_zone = hidden hot-spot estimate). EV.TWIN sets the twin kind.
- 20:15 truth throughput ~0.5x real time per core; q4.py (F1 H1 HS H2 M1 -> truth2/ then moved) runs alongside q1; N0_10 dropped for cost unless time allows; F2_10 later.
- 20:45 devstudy.py (study_dev.json): D2 and D3 done; rings280_phys best on both (D2 2.10, D3 0.36 K). D1 pending.
  Main study started on N0, S1 (est/main_*.json); twin = EV.TWIN ring2x1 phys.
- 21:00 First results (ring twin): N0 EKF 0.04 K (open loop 0.03 -> P1 fails there by design), H3 0.37 vs probe 6.4 (heat
  factor 11.15 vs 11.11), F1 0.27 vs 3.8, S1 5.3 vs 15.9 (cov 0). Location ~25 % because the twin is axisymmetric:
  added loc_rz (same r and z bins) and sector spread (truth) as reported extras. est/main_* recomputing.
  Downloads planned: twin_models.npz + gocfdtwin_appendix.py (numpy EKF, written separately from twin.py), demo
  signals, truth_compact/*.npz (compact.py), scripts; flows not shipped (regenerate from OpenFOAM cases).
- 21:20 devstudy complete: rings280_phys chosen (D1 0.12, D2 2.10, D3 0.36 K; mean 0.86). Paper module, figure script,
  live figure (gtw.html/js/css), verify_numbers.py, make_zip.py, README written (text conditional on results).
  Appendix filter reproduces the study filter (F1 RMS 0.2653 vs 0.2651). Pipeline registered (build.py, journal_pages,
  seo_titles, finder.json). Waiting on truth F2, H1, C1, M1, H2, HS; fa study N0 F1 running.
- 22:30 ALL TRUTH DONE (10 x 100 L, D1-D3, F2_10). Main study done. Pass rule (summarise): P1 PASS 9/10 (N0 fails),
  P2 FAIL 69 %, P3 FAIL 25 % (axisymmetric twin; r-z right less often), P4 FAIL (M1: twin never alarms), P5 FAIL 4/10.
  Headline does not hold. Remaining: alarms H2, layout M1 (running), runtime, fig8, export demo, compact, build, zip,
  page, PDF, headless checks.
- 23:10 DONE (nothing committed). Final: P1 PASS 9/10, P2 FAIL 69 %, P3 FAIL 25 %, P4 FAIL (M1 twin never alarms;
  0 false alarms in 120 seed-runs), P5 FAIL 4/10. Headline does not hold. Build OK (4,768 words, 30 refs, 9 figs,
  7 tables); page post/<slug>.html + cover via add_journal_paper (house script also touched insights.html, index.html,
  sitemap.xml, post counts); PDF assets/journal/pdf/chmltech-journal-vol106-issue0.pdf (29 pp, ISSUE 0 placeholder);
  zip 7.2 MB clean-unzip verify_numbers 0 failures, appendix runs on demo signals; headless 1280/390 no errors/404s/
  hscroll, live figure animating. Review copy: /mnt/user-data/outputs/CFD_digital_twin_paper_draft_review_V1.pdf.
  COMMIT LIST (at release): paper_v106_gocfdtwin.py, figure-scripts/gocfdtwin_figs.py, figures/<slug>/, live/gtw.html,
  assets/js/gtw.js, assets/css/gtw.css, content/journal/<slug>.json, post/<slug>.html, covers, PDF, zip + appendix,
  build.py/journal_pages.py/seo_titles.py/finder.json edits, and models/gocfdtwin/ scripts + small json/md only.
  KEEP OUT: models/gocfdtwin/{truth,truth2,flows,cases,cases_go,est,fields,truth_compact,__pycache__}, *.log, watcher.sh, q4.py.
  TODO at integration: ISSUE and GO_ISSUE (companion paper issue) in the paper module, rebuild PDF/zip/page.

## Correction (red-team fixes, 23 Dec)
- The clock times in this file were written by hand and are not reliable relative to the file modification times; they
  cannot show the order of work. The paper and PREREGISTRATION.md (shipped in the zip in place of this file) say so.
- Red-team fixes applied (see content/cfd/redteam/journal_gocfdtwin.md); pass rule and verdict unchanged; CFD truth not rerun.
