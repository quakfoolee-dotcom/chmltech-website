# Red team: Chmltech Online Journal Vol. 106, Issue 28, "Can an AI Agent Set Up and Run a CFD Case? Fifteen Attempts at Five Problems in OpenFOAM"

Reviewed 2026-12-05 in worktree `/home/claude/cw-p7` (branch `journal-v106-i28`, uncommitted). Every check ran on scratch copies under
`/tmp/rt28/` (the model folder, all 15 attempt folders, and the unzipped download). I did not edit any builder file. I did not open
`/home/claude/chmltech-website` or `/home/claude/cw-p5`. Nothing is left running.

## What was checked and found correct

- **score.py rerun** on a copy of all 15 attempt folders. The output (`/tmp/rt28/scores_rerun.json`) matches `scores.json` field for
  field (only `folder` differs). Totals are 15,15,15 / 15,15,15 / 15,15,14 / 15,15,15 / 13,14,15.
- **logcheck.py rerun**: `logcheck.json` is identical. pipe_d12 gives 5.05%, V2 2.59% and M4 0.03%. **summarise.py rerun**: `results.json` and
  `RESULTS.md` are identical, and all 41 of 41 excerpts in `facts.json` were found in the reports.
- **verify_numbers.py**: all 13 checks pass. 79 numbers appear in the text: 59 trace to results.json and 20 are hand-written and listed.
  The paper JSON abstract equals `fill(ABSTRACT_T)`. Every table value in the JSON is a V-placeholder value.
- **Appendix script on every log that score.py flags** (about 110 logs in T1, T4 and T5). Only `T5/a1/pipe_d12` (5.05%) and
  `T5/a2/runs/V2` (2.59%) give a WARNING. All the others give OK, at most 0.06% (T4 a1 `lowRe_N240_g1000`). T5 a3's fixed-gradient logs carry no
  meanVelocityForce line, so they give "no monitored value". The appendix claim "flagged the two deducted runs and passed the answer runs" holds,
  with the caveat that T5 a3's answer runs were not tested by the default monitor.
- **The builder's two notes, verified:**
  - REVIEW.md's pattern summary has the two off-by-one counts. It says "14 of 15 attempts scored 13 or more", but all 15 did (minimum 13).
    It says "13 of 15 earned full answer points", but 14 did. The paper uses the correct 14 (`O["full_answer"]`).
  - T4 a2's raw CFD is 55.48–60.84 kPa/100 m (SST + Wilcox-2006 at N=120/240: 55.48/55.57; k-ω + 1988: 60.84; SST + 1988: 60.09–60.25), which is −18.5% to −10.7%.
    REVIEW.md's "56.5–56.8 kPa/100 m, −17%" for "all three T4 attempts" is wrong for a2. T4 a2's own `review.json` correctly says 55.5–60.8.
- **Reference values (independent recompute from the briefs):**
  - T1, Hagen–Poiseuille: V = 1.70711 m/s, Re = 990.1, Δp = 195.554 kPa/100 m, u_max/u_mean = 2 exact.
  - T4, Colebrook: Re = 99,009, ε/D = 1.099e-3, f = 0.022523, Δp = 68.138 kPa/100 m. The T4 a1 reviewer also reproduced 68.14.
  - T5: Dh = 50.59 mm, Dh/Dc = 0.0214, Re ≈ 91,000, Gnielinski ≈ 5,990 W/m²K, which agrees with the cited 5,986.
  - Issue 26 (`content/journal/heat-transfer-in-plain-dimple-…json`) states 5,801 W/m²K, 364 Pa/m, about ±10%, and −3% vs Gnielinski, as quoted.
  - Driver & Seegmiller: the NASA Turbulence Modeling Resource 2DBFS page (https://tmbwg.github.io/turbmodels/backstep_val.html) gives
    "x/H reattach = 6.26 +- 0.10", Re_H ≈ 36,000 and δ ≈ 1.5H. The brief (44.2 m/s, H 12.7 mm, 20 °C: Re_H ≈ 37,000, expansion 9/8) matches.
  - Botella & Peyret −0.3885698 at y = 0.1717 is the standard tabulated value. Ghia's 129² value −0.38289 at 0.1719 matches the agents' recollection.
  - Part 4 (5.39–6.39) and Part 5 (195.5, 56.7, −17%) match the site articles.
- **References:** every DOI resolves through doi.org (302 to the publisher). Crossref metadata (authors, title, journal, volume, issue, pages) match
  for Botella & Peyret, Ghia et al., Driver & Seegmiller, Colebrook, Petukhov, Menter and Celik et al. The NIST AI 100-1 DOI resolves. The OpenFOAM v1912 page returns 200.
  The EGBC advisory (v1.0, 22 Nov 2024) is real. All internal links use `https://www.chmltech.com/post/<slug>.html`, and every slug except i27 exists in `post/`.
- **Agent facts quoted in the text, checked in the reports:**
  - T1: the wedge bias of +0.19% (a1, a2) and 0.07% at 5° (a3).
  - T2: 64²/128²/256² meshes, −0.3824 at 128², the "from memory" phrases, ±0.001/±0.002.
  - T3: SA 6.04 (a3) and 6.08 still falling (a2); ±0.02H and ±0.4H; the Driver-Seegmiller-type docstrings in a1/a2 `mkcase.py`.
  - T4: ks+ 5.8; 67.3 and 66.71 at Ks = 0.090 mm; ±5 kPa/100 m and ±10%.
  - T5: 5,610 / 358.4 straight; −9% h and +9.4% Δp; 2% drift per halving; raw 5,410; 347–363; +7.5% coil; ~5,800 design; ±10/±5, ±10/±5, ±8/±5.
  - Cost: 765/997/240 s and 4,084/1,403/3,919 s, with the tool calls and tokens matching trials.json. Three attempts were resumed (T2 a1, T2 a3, T5 a2).
- **Live figure:** I served the repo root and opened `content/cfd/previews/journal_i28.html` in Chromium (Playwright) at 1280 and 390 px.
  - There were no console errors or warnings and no failed requests.
  - The view cycles by itself (T1 → T2 after about 9 s), and the canvas hash changes every 1.5 s.
  - After picking T3, T5 and "Compare all", the view stays pinned and keeps animating.
  - Nothing overflows the figure box, and all six tab labels fit.
  - Numbers shown (errors, grades, totals, means) match results.json.
- **PDF:** 20 letter pages with no raw TeX, no `<<placeholders>>` and no stray promo page. Tables are full width and not cut off. It ends with the references and the citation.
- **Zip:** unzips cleanly to 65 files and 568 KB. `python3 -I summarise.py` rebuilds `results.json` and `RESULTS.md` **byte for byte**, identical to the repo copies.
  Every attempt file in the zip is identical to the trial folders. The appendix script runs.
- **House style:** Canadian spelling (modelled, centreline, metre, judgement), Vancouver in the author block and the briefs, two KaTeX equations, no "Drawn by the author".

## Blockers

None.

## Majors

| ID | Location | What is wrong | Evidence | Fix |
|---|---|---|---|---|
| M1 | `REVIEW.md` (shipped in the zip as "the reviewer's summary"); README_download.md | REVIEW.md has more errors than the two counts the README flags. (a) Near-misses: "In all three T4 attempts, the raw rough-wall CFD (k-ε, Ks = 0.045 mm: 56.5–56.8 kPa/100 m, −17%)". T4 a2 used neither k-ε nor wall functions, and its raw range is 55.48–60.84 (−18.5% to −10.7%). The paper itself is right ("11 to 19%"). (b) "T3 attempts ran Spalart–Allmaras as a model spread (6.04–6.08…)": only a2 and a3 did; a1 ran SST only. (c) pipe_d12: the deduction text says "dp still creeping (88.11 → 88.30 Pa/m)" from about iteration 1000, while the auto-check summary says "5.3% change". logcheck gives 5.05% from the first skip at iteration 376. (d) V2: "dp fell 2.7% (208.8 → 203.4 Pa/m)", but those numbers give 2.59%, as logcheck and the paper say (2.6%). | `T4_rough_pipe/a2/report.md` results table; `T3_backstep/a1/report.md` (no SA run); `/tmp/rt28/agentcfd/logcheck.json`; recompute 5.4/208.8 = 2.59%. | List all six corrections in README_download.md, or add an erratum block at the top of REVIEW.md (keep the original text below it). Rebuild the zip. |
| M2 | §3.1 "given the brief and nothing else: no access to this conversation, the site or the other attempts" | This overstates the control. The agents had shell access to the same filesystem and were only *told* not to read the site or other folders. §8 says correctly that a read leaving no trace "cannot be ruled out". The Method contradicts the Limits. | Task briefs ("Do not read, search or open anything under …"); REVIEW.md "Could not be verified"; §8. | "…given the brief and nothing else. It had no memory of this conversation and was told not to open the site's files, the other attempts' folders or the web (Section 8 explains what could be checked)." |
| M3 | Intro, ref [13] (i27, `a-flow-solver-in-the-browser-the-lattice-boltzmann-method-behind-the-live-cfd-figures`) | The cited Issue 27 is not in this worktree. There is no `post/…html` and no `content/journal/…json`. If Issue 28 publishes first, the link 404s, and the issue numbering has a visible gap. | `ls post/a-flow-solver-in-the-browser-*` finds nothing; `grep -rl lattice-boltzmann content/journal/*.json` matches only the i28 JSON. | Publish i27 first, or drop [@i27] from "The tools are those of…" until it exists. |
| M4 | §1 Table 1, §5 (T5), Conclusions bullet 5 | The T5 excellent band (±10%) equals the reference's own stated uncertainty (±10%, Issue 26). The grade boundary that drops a1 to "acceptable" (−11.9% against 10%) therefore cannot be resolved by this reference. The paper treats a1's lower grade as a finding ("graded lower against a straight-channel reference") without saying this. Supporting this: a1's own straight run is −3.3% from the reference, the closest of the three. | reference.json T5 `bands` [10, 20, 35]; Issue 26: "coefficients carry about ±10%". | Add one sentence in §5 and in Limits: "The reference carries about ±10%, the same as the excellent band, so the grades on T5 cannot separate answers within about 10% of each other. a1's straight run, 3.3% from the reference, is the best cross-check that its set-up is sound." |

## Minors

| ID | Location | What is wrong | Evidence | Fix |
|---|---|---|---|---|
| m1 | §5 T4 paragraph, last sentence; verify_numbers.py "T4 a1, a3 raw CFD would grade poor" | "Graded on the CFD alone, a1 and a3 would have scored poor." a2 would also have scored poor on either of its raw values. 55.48 is −18.5% and 60.84 is −10.7%; both are above the 10% acceptable band and inside 20%. As written, the sentence implies a2 would not. | Bands 5/10/20; facts `t4_a2_raw_lo/hi`. | "…all three would have scored poor." Extend the verify check to a2. |
| m2 | Abstract ("In the second and third, the agents recalled the published benchmark values"); Conclusions ("benchmark values the agents recalled (T2, T3)"); live note in Compare all ("benchmarks the agents knew (T2, T3)") | This overgeneralizes. T3 a3 cited no benchmark (REVIEW.md: "T3 a3 … cite no reference value"). §5 and Table 5 say it correctly ("two step attempts"). | `T3_backstep/a3/report.md` only recalls "typically 6–7 step heights". | "In the second, all three agents recalled the benchmark, and in the third, two of three." Make the same change in the conclusion and the live note. |
| m3 | §4.3, Table 5 ("pressure gradient moved a further 5%") | The 5.05% is measured from the first ω skip at iteration 376. In the 250–500 block only 79 of 250 ω solves were skipped, and the gradient was still in its start-up transient (0.0934 at 376, 0.0862 at 750). From about iteration 1000, when ω is skipped on 245–250 of every 250 iterations, the gradient moved 0.8% (0.08795 → 0.08868). The figure is correct by the script's definition but reads as if the run drifted 5% with ω frozen. | `T5_halfpipe/a1/pipe_d12/log.simpleFoam`: values at 376/750/1000/2500 and skip counts per 250 iterations (my script, `/tmp/rt28`). | Add "(most of it before ω had stopped being solved altogether; 0.8% after)". Alternatively, report the change from the iteration after which most solves were skipped. |
| m4 | Table 1 T1 "195.51 kPa/100 m … exact"; Table 2 "Within 0.03%"; T4 68.11 | The reference values are not exact for the brief's own inputs. Hagen–Poiseuille at 8.09 m³/h and D 40.94 mm gives 195.554, and Colebrook gives 68.138. Both reference numbers sit 0.02–0.04% low, consistent with Part 5 using a slightly lower velocity. The T1 "errors" of +0.02/+0.03% are therefore the reference's error; the agents are exact to 0.003%. No grade changes. | My recompute; T4 a1 `review.json` "reviewer reproduces f=0.02252, 68.14". | Recompute both references from the brief inputs in reference.json (195.55, 68.14), or footnote that they come from Part 5's rounded flow and that the T1 agents match the exact value to 0.003%. |
| m5 | §6 "eight hours of review for each study once trained [@cfdcost]" | Part 6's 8 hours is "Your engineer's review of a *bought* study", i.e. an outsourced one. It is not in-house review once trained. | Part 6 JSON: "Your engineer's review of a bought study — 8 hours a study (Assumption)". | "…and eight hours for an engineer to review each study bought from a consultant [@cfdcost]". |
| m6 | §4.4 "without a correction for skewed cells" | a1 says "without non-orthogonal correction", and non-orthogonality is not skewness. | `T5_halfpipe/a1/report.md` §3. | "without a non-orthogonal correction". |
| m7 | Conclusions bullet 1 "every reported number confirmed by the reviewer from the files" | The reviewer confirmed the numbers it *could* recompute (§3.3 says this correctly). Not every number was recomputed. | REVIEW.md opening: "Where a number could be recomputed …". | "…every number the reviewer recomputed from the files matched". |
| m8 | §4.2 "compared its answer with an exact solution or a correlation without being asked" | This holds for T1, T4 and T5. In T2 the comparison was with a recalled benchmark. In T3 the hand checks were on the inflow boundary layer (Coles–Fernholz Cf), not on x_r; the T3 a1 review says "none quantitative for xr". | `review.json` flags T3 a1–a3. | "…and checked its work against an exact solution, a correlation or a recalled benchmark without being asked". |
| m9 | §3.1 "At most two ran at a time, and the half-pipe attempts ran one at a time" | This cannot be verified from the published log. `trials.json` has a start time only for T1 a1 and no finish times. | `trials.json`. | Keep it only if the harness timestamps can be added to trials.json. Otherwise write "were planned to run …". |
| m10 | Fig. 5 (a) and (b) | These are bar charts with truncated value axes: (a) starts at 4,750 W/m²K and (b) at 300 Pa/m. This exaggerates the visual difference between attempts (the a1 bar looks less than half the others). | PDF p. 12 render. | Use dots or lollipops on the truncated axis, or start the bars at zero. |
| m11 | Live figure at 390 px | In "Compare all" the row labels and axis ticks render at about 5–6 px, and in task views the canvas labels ("Along the channel", "Vessel wall …") are about 5 px. They are unreadable on a phone. The side panel stays legible. | `/tmp/rt28/shots/live_390_all.png`, `live_390_4.png`. | Below about 500 px, stack the rows with larger labels, or draw the canvas labels as HTML text over the canvas. |
| m12 | Table 1 and text: x_r/H, u/U, Dh/Dc, 1 + 3.5 D/Dc, u_max/u_mean | Symbols are plain text, not LaTeX (house style: `im()`). | Paper source lines 164, 227, 247. | Typeset them inline with KaTeX. |
| m13 | Refs [3] and [9] | The cited titles differ from the posts. Part 3 is cited as "The mesh: Why …" but the post is titled "The CFD Mesh: Why …". Part 4 omits its subtitle ("…: Six Models, One Step and a Measured Answer"). | `content/articles/*.json` titles. | Use the posts' titles. |
| m14 | Ref [6] EGBC | The link goes to a PEO-hosted copy, and the PDF's first page is PEO's Ontario adoption notice, odd for a BC paper. | Downloaded PDF, p. 1. | Link EGBC's own copy on egbc.ca. |
| m15 | Ref [7] APEGA | The details "first published July 2025; posted March 23, 2026" could not be verified: apega.ca returned "currently unavailable" during review. The page itself is indexed under that URL and title. | `curl` → title "APEGA.ca is currently unavailable". | Recheck before publication. |
| m16 | REVIEW.md mentions `scores_auto.json` | That file is referenced but not in the zip. | Zip listing. | Add it to the zip or drop the mention. |
| m17 | PDF reference list | Long URLs are visibly truncated in the link text (e.g. "…against-hand-calculations.ht"). | PDF p. 19. | Allow URLs to wrap, or show the DOI or short slug. |

## Notes on the conclusions (no change required beyond the items above)

- **"The rubric hits its ceiling":** this is supported. All 15 attempts scored ≥ 13, 177 of 180 process points were awarded, and the paper
  correctly reads T1 as exact, T2/T3 as benchmark-checkable, T4 as judgement, and T5 as the only own-CFD test.
- **T5 a1 (curvature):** a1's direction (lower h on the inner, vessel-side wall; Δp +9.4% against Ito's +19% for a circular tube) is physically plausible.
  It agrees with the known lower heat transfer on the inner side of curved tubes. It contradicts Issue 26's statement that leaving curvature out "is conservative" for the vessel wall.
  The paper's "nothing in this study settles which is right" is fair. The straight-channel reference is defensible as a straight-channel value, but not as a value for the coiled jacket the brief describes (see M4).
- **T5 a3 (anchoring):** this is described accurately: raw 5,410 (−6.7%) against anchored 5,440, and raw Δp 347–363 against 360.
- **Stated uncertainty:** the comparisons hold; verify_numbers checks them. "If anything, cautious" fits T1–T3. In T5, a1's band was exceeded only against the straight reference.
- **Limits:** these are stated plainly in §8. They cover the same model family for subjects, reviewer and author; no human reviewer; small sample; breach checks from files only; cost for two of five tasks (with T5 a2 partial in §6 and Table 4); and one install with broken function objects.

## Verdict

**FAIL (no blockers; 4 majors).** The numbers in the paper are right and reproducible: score.py, logcheck.py, summarise.py, verify_numbers.py and
the zip all rerun to identical outputs, and every reference DOI resolves to the cited paper. The majors are presentation and evidence-package issues, each a text-level fix:
- correct REVIEW.md in the download (M1);
- align §3.1 with the Limits (M2);
- resolve the i27 citation (M3);
- state that T5's band equals its reference uncertainty (M4).

After these and the minors m1–m2, it should pass on recheck.

---

## Confirmation pass (2026-12-05, second review)

I reran everything on fresh scratch copies under `/tmp/rt28/` (`c2/`, `zip2/`, `site/`, `rb/`, `pdf2/`), and judged each finding from that output rather than from the builder's claims. I edited nothing in the worktree except this file. No server or browser is left running.

### Reruns
- **verify_numbers.py**: all 16 checks pass. The 3 new checks are: a2 also poor; the exact T1/T4 references are 0.02% and 0.04% above; pipe_d12 moved 0.8% after about iteration 1,000. The text has 85 numbers: 64 traced to results.json and 21 hand-listed, with none unlisted.
- **logcheck.py** on copies of the three logs: `logcheck.json` is byte-identical to the committed one.
  - pipe_d12: 5.05% after the first skip; skipped on ≥95% of iterations from 1,000, with a change of 0.83% after that.
  - V2: 2.59%; never ≥95% skipped (9,224 of 14,478 iterations from 25,522).
  - M4: 0.03%.
- **score.py**: no differences from `scores.json`.
- **summarise.py**: `results.json` and `RESULTS.md` are byte-identical.
- **Clean unzip** to `/tmp/rt28/zip2`: `python3 -I summarise.py` rebuilds both files byte for byte, identical to the repo.
  - `scores_auto.json` is now included; it is score.py's output without the reviewer's points, as stated.
  - `REVIEW.md` matches the repo copy, and the zip README equals `README_download.md`.
  - All 45 attempt files are identical to the trial folders, and `agentcfd_appendix.py` equals the copy in `assets/journal/code/`.
- **build.py** (`paper_v106_i26`, `paper_v106_i28`) in a scratch copy reports OK for both. Both JSONs are byte-identical to the committed ones.

### Status of each finding

| ID | Status | Evidence |
|---|---|---|
| M1 REVIEW.md errors | **Fixed** | Erratum block at the top of REVIEW.md, repeated word for word in README_download.md, with all six items. I checked each against the files: 87.57 → 88.30 Pa/m is ρ 995.65 × 0.087954 → 0.088684 (0.83%), and 88.11 is the value at iteration 1,250. T4 a1 and a3 k-ε are 56.52–56.76; a2 is 55.48–60.84; V2 is 2.59%. |
| M2 §3.1 access | **Fixed** | "…was told not to open the site's files, the other attempts' folders or the web; it was not prevented from doing so, and Section 8 explains what could be checked." |
| M3 i27 citation | **Not fixed** | Ref [13] is still cited in the Introduction. `post/a-flow-solver-in-the-browser-…html` is not in the worktree, and the live URL returns **404**. |
| M4 T5 band = reference uncertainty | **Fixed** | Stated in §5, §8 and Conclusions: "the grades on T5 cannot separate answers that lie within about 10% of each other", and a1's straight run is 3.3% off, "the closest of the three". |
| m1 a2 also poor | **Fixed** | "Graded on the CFD alone, all three would have scored poor." The verify check now covers a2 at both ends. |
| m2 recall overgeneralized | **Fixed** | The abstract reads "In the second, all three agents recalled the published benchmark, and in the third, two of three did." Conclusions say "(all of T2, two of three in T3)", and the live note says "(all of T2, two of three in T3)". |
| m3 5% transient | **Fixed** | §4.3 adds "once ω was skipped almost every iteration, from about iteration 1,000, the gradient still moved 0.8%". The value comes from logcheck. |
| m4 reference offsets | **Partly** | §2 now gives 195.55 and 68.14 and the 0.02% and 0.04% offsets, and Table 2 says "(within 0.003% of Hagen–Poiseuille)". reference.json is unchanged, which is right because it was fixed before the trial. Three places still say the agents matched within 0.03%, framed against Hagen–Poiseuille or as "actual error" — see N1. |
| m5 Part 6 eight hours | **Fixed** | "eight hours for an engineer to review each study bought from a consultant". |
| m6 skewed / non-orthogonal | **Fixed** | "without a non-orthogonal correction". |
| m7 every number confirmed | **Fixed** | "every number the reviewer recomputed from the files matched". |
| m8 compared its answer | **Fixed** | "checked its work against an exact solution, a correlation or a recalled benchmark". |
| m9 concurrency unverifiable | **Fixed** | "were planned to run at most two at a time … the log does not record start and finish times for all of them". |
| m10 Figure 5 truncated bars | **Fixed** | Now dot charts. "Axis does not start at zero" appears on both y-axes and in the caption. Excellent bands span 5,221–6,381 W/m²K and 327–400 Pa/m (±10%, correct), and a3's raw values are shown as bars. One nit, N4. |
| m11 live labels at 390 px | **Fixed** | Headless Chromium at 390 px: canvas text is about 11 CSS px (the font now scales with canvas width), and the smallest SVG text in every view, Compare all included, is 11 px tall. Labels are short on narrow canvases ("T1 Δp", "T3 x_r/H"). See `/tmp/rt28/shots/c2_390_*.png`. |
| m12 KaTeX symbols | **Fixed** | 8 KaTeX elements and 0 `.katex-error` on the preview: 2 display equations plus inline \(u_{\max}/u_{\mathrm{mean}}\), \(u/U\), \(y/L\), \(x_r/H\), \(D_h/D_c = 0.021\) and \(1 + 3.5\,D_h/D_c\). No raw TeX in the PDF text. Layout nit in N2. |
| m13 post titles | **Fixed** | [3] "The CFD mesh: Why…" and [9] "Turbulence models in plain language: Six models, one step and a measured answer" now match the posts. |
| m14 EGBC link | **Partly** | The reference still links the PEO copy, but now says "Copy reproduced by Professional Engineers Ontario; no copy on egbc.ca could be found". EGBC does have an announcement page, https://egbc.ca/News/Articles/New-Practice-Advisory-on-AI (found by web search; it returned 403 to curl behind Cloudflare). Linking it, or adding it beside the PDF, would complete the fix. |
| m15 APEGA details | **Unverifiable** | apega.ca still returns "APEGA.ca is currently unavailable". The URL and title are indexed under that name. Recheck when the site is back. |
| m16 scores_auto.json | **Fixed** | It is in the zip, and the README and erratum describe it. |
| m17 truncated reference links | **Fixed** | Link text over 80 characters now ends "…". Seven of the 23 references are affected on the preview page and in the PDF. |

### New issues found in the fixes (all minor)
- **N1, residual from m4.** After the fix, three places say the agents matched the exact solution "within 0.03%". They match it within 0.003%; 0.03% is the offset from the rounded reference.
  - §4.5: "a3 put its numerical uncertainty at ±0.1%, against an actual error of 0.03%".
  - §5: "each checked its result against Hagen–Poiseuille and matched it within 0.03%".
  - Live figure T1 note (`agentcfd_figs.py` line 192, and `acf28.html`): "matched Hagen–Poiseuille within 0.03%".

  Fix: "within 0.003% of Hagen–Poiseuille (0.03% of the reference)", or say "against the reference" in §4.5.
- **N2, Table 3 wrapping.** In the a2 row, "\(D_h/D_c = 0.021\)" breaks across lines inside its narrow cell: "D_h/D_c =" on one line and "0.021" on the next (PDF p. 9). Fix: put the expression in the Notes column or shorten the cell text.
- **N3, Table 5 wording.** "(in a1's run 0.8% after ω was skipped almost every iteration; in a2's, 2.6%)" reads as if V2 also reached near-total skipping. It never did (64% of iterations). Fix: "in a2's, 2.6% after its first skip".
- **N4, Figure 5 label.** The label "392" rounds 392.5 half-to-even, while Table 2 and Table 3 give 392.5. Use one decimal or "393".
- **N5, PDF layout.** The PDF is now **21 pages**, not 20; the extra page is reflowed text. The "References" heading sits alone at the foot of p. 18, and the list starts on p. 19. Otherwise the PDF is sound:
  - no raw TeX or placeholders, no promo page, tables not cut off;
  - it ends with the citation box;
  - the PDF title metadata is now the full paper title.

### Live figure at 1280 and 390 px (preview served from the repo root)
- No console errors or warnings and no failed requests.
- It cycles on its own (T1 → T2 after about 9 s).
- After each of the six views was picked, the canvas changed on every 1-second sample, so it keeps animating, Compare all included.
- No element overflows the figure at either width, and the page has no horizontal scroll.
- The numbers shown match results.json.

### Shared renderer change
- **What changed.** `git diff` shows that the only shared rendering file changed is **`content/gen/journal_pages.py`**, and only on the reference line in `build()`. The link text changes from a hard cut `[:80]` to `t if len(t) <= 80 else t[:79] + "…"`. The `href` is untouched.
  - The other shared-file edits only add an entry each: the i28 key in `TOPIC` (same file), `seo_titles.POST_TITLES`, `content/insights/finder.json`, and `build.py`'s `PAPERS` list.
  - "Site links drop .html" is **not** a renderer change. It is only the i28 paper's own REFS URLs. Both forms return 200 on chmltech.com, and older papers already mix the two.
- **Earlier issues rebuilt.** I rebuilt Issues 26, 22 and 25 in a scratch copy with `add_journal_paper.py`, once with HEAD's `journal_pages.py` and once with the new one, and diffed the outputs.
  - The only differences are reference link texts longer than 80 characters: 4 in Issue 26, 5 in Issue 22 and 5 in Issue 25. Each changes from "…80 chars" to "…79 chars…".
  - There are no other differences, the hrefs are identical, and no HTML entity is split: I scanned all 937 reference URLs in 49 papers and none cuts an `&amp;`.
- **Effect on published pages.** On the next full site build, the reference link text will change in this way on **43 of the 49** journal pages. The change is cosmetic and arguably an improvement, since the old cut left fragments such as "….ht". Nothing else on those pages changes.
- **Caveat.** The single-page builder does not reproduce the committed pages byte for byte even with HEAD's renderer: it leaves out the SEO titles, asset version tags and dates that later passes add. So the comparison isolates the renderer change. It is not a full-site rebuild.

### Verdict
**Not yet ready to publish: one major remains, plus small text fixes.**
- **M3:** the cited Issue 27 page does not exist and 404s on the live site. Publish Issue 27 before Issue 28, or drop [@i27] and ref [13].
- **N1:** correct the three "within 0.03% of Hagen–Poiseuille" statements.
- Recommended before publication: m14 (EGBC page), N2–N5. Recheck m15 when apega.ca is back.

All other majors and minors are fixed, and the numbers, zip, live figure and PDF are sound. Once M3 and N1 are done, the paper is ready to publish without another full pass. The renderer change is safe for the published papers.
