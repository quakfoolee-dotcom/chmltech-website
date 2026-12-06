# Red team: Chmltech Online Journal Vol. 106, Issue 30, "How Fine Does the Mesh Need to Be?"

Reviewer: independent red team, 2026-12-05. Worktree `/home/claude/cw-p4` (branch `journal-v106-p4`, uncommitted).
All reruns were done in scratch copies under `/tmp/rt30/`, one core at a time. Nothing in the worktree was edited except this file.

## What was rerun, and what held

| Check | Result |
|---|---|
| `summarise.py` in a scratch copy of the repo | `results.json` rebuilt **identical** to the shipped one |
| `verify_numbers.py` | 48 of 48 checks pass |
| `build.py paper_v106_i30` in scratch | paper JSON rebuilt **byte-identical** |
| `meshcost_figs.py` in scratch | all six SVGs rebuilt; differences are matplotlib clip-path IDs only. `live/msh30.html` rebuilt byte-identical |
| `make_zip.py` in scratch | zip rebuilt **byte-identical** (deterministic) |
| Clean unzip of `chmltech-mesh-accuracy-per-hour.zip` (423 files, 2.3 MB) and `python3 -I meshcost/summarise.py` | rebuilds `results.json` identical to the repo's. Appendix script in zip = `assets/journal/code/meshcost_appendix.py` |
| Cavity reruns (OpenFOAM v1912, set-up written by `cavity.py write`, `system/` and `0/` identical to the shipped cases) | gw80: 544 iterations (same), CPU 2.68 s (paper 3.1 s); up80: 676 iterations (same), 3.25 s (3.2 s); lu160: 3,231 iterations (same), 77.3 s (73 s). No "No Iterations 0" in any log. |
| Independent post-processing (my own script: centreline interpolation plus a cubic spline with wall points, not the builder's 3-point parabola) | u min agrees to 0.005% or better on 80² and finer meshes (gw80 −0.386483 vs −0.386500; lu320 −0.3882253 vs −0.3882247; gw320 −0.3884769 vs −0.3884774; up320 identical). On 20² meshes the extraction method changes the error by about 0.03 to 0.07 points, which is negligible. |
| Jacket rerun, hp_L0 (written by `halfpipe.py write` from the clean zip, run with Issue 26's `jacket/run.py`) | Nu 462.02, h 5,608.4 W/m²K: **same as the paper and as Issue 26 coarse**. CPU 55 s against 63 s in the paper. No skipped solves in any hp_* or cavity log (checked with zcat). |
| CPU noise | my reruns differ from the paper's by −15% (gw80), +1% (up80), +6% (lu160) and −13% (hp_L0). The stated "about 16%" is confirmed. Conclusions that rest on factors of 5 or more (for example, wall-packed vs uniform to 1%, ×6) survive this noise. |
| GCI arithmetic | `gci.py` follows Celik et al. (2008) Eqs. 1–4 correctly (sign s, the iteration for q(p), ext, GCI = 1.25·e_a/(r^p−1)). Paper Eqs. (1)–(4) are typeset correctly. Coverage recount: 27 defined triplets, 26 covered, 0 undefined, worst ratio 1.012 (lu 20–80 u min, 1.274% against 1.259%). |
| Level-3 prediction | from L0–L2, p = 0.748, prediction 5,865.6 vs 5,868.1 W/m²K actual (−0.043%). Correct. |
| Consistency with Issue 24 / 26 / Part 3 | Reactor runs equal Issue 24's (cells, Np, CPU), GCI 7.97% = Issue 24's. hp_L0–L2 reproduce Issue 26 to < 0.5 W/m²K. lu20–lu160 reproduce Part 3 u min and iteration counts. |
| References | Crossref confirms all DOIs and details: Richardson & Gaunt 1927, *Phil. Trans. R. Soc. A* 226, 299–361, doi 10.1098/rsta.1927.0008 (**this is correct**: the builder's open question is settled); Botella & Peyret 1998, *Comput. Fluids* 27(4) 421–433; Celik et al. 2008, *JFE* 130(7) 078001; Roache 1994, *JFE* 116(3) 405–413; Menter 1994, *AIAA J.* 32(8) 1598–1605. The Botella–Peyret extrema (−0.3885698 at y 0.1717; 0.3769447; −0.5270771) are the values used in Part 3; I could not open the paywalled primary table to recheck them. All eight /post/ slugs exist in the repo. |
| PDF | 20 pages, no blank last page (ends with "How to cite"), no raw TeX, no `<<…>>`, no "Drawn by", no exam promo; tables full width and uncut. |
| `print_pdf.py` change | safe. `.j-cite-box` has only `border-top` and `padding-top` in `journal.css`, so removing its bottom padding and margin, and the bottom padding of `section.j-wrap` and `main#main`, only trims trailing white space. No other paper's PDF was regenerated in this worktree. |
| Live figure (Playwright, preview `content/cfd/previews/journal_i30.html`, 1280 and 390 px) | no console errors or page errors; animates on its own; keeps animating after a case is picked and after "Compare all" (the notes cycle through every series); no horizontal overflow; smallest rendered text 11.1 px at both widths. |
| Preview page | KaTeX: 0 errors and no raw TeX in the text; all six tables span the column (778 of 780 px). |
| Spelling and location | Canadian spelling throughout (centreline, colour); "Vancouver" only in the address. |

## Blockers

None.

## Majors

**M1. A false comparison in §4.1.** The text says "the 80² wall-packed mesh, 0.53% off, beat the 160² uniform mesh at 0.34%". The numbers say the opposite (0.53% > 0.34%).
*Fix:* use a true comparison, for example: "the 160² wall-packed mesh, 0.11% off in 61 s, nearly matched the 320² uniform mesh (0.09%, 18 min) at a seventeenth of the CPU time", or "the 80² wall-packed mesh (0.53%) beat the 80² uniform mesh (1.27%) and came close to the 160² uniform mesh (0.34%) at a twentieth of its CPU time".

**M2. The paper gives three different cost projections for the same target, and the text describes the wrong method.**
- §5 says that beyond the finest mesh "the time is projected from the observed order and the growth of cost between the **two finest meshes**". `summarise.summary()` actually uses `cost_fit`, a log–log fit over the three finest cavity meshes, the three finest jacket meshes or all three reactor meshes.
- Table 6 (`desktop_plan`) and the appendix script do use the ratio of the two finest meshes.
- The appendix also defines the target as a **GCI** of 1%, whereas Table 5 targets a **1% change from the extrapolated value**.

The results disagree by large factors:

| Case, 1% | Table 5 | Two-finest α, same definition | Appendix script (`--target 1`) |
|---|---|---|---|
| Jacket | 12 days | 23 days | 2,178 h, about 91 days |
| Reactor | 447 days | about 1,540 days | 170,278 h, about 19 years |

A reader who runs the appendix "to see what one more level would cost", as the callout invites, will get numbers 7 to 15 times those in Table 5.
*Fix:* use one cost model and one target definition throughout, say which in the Table 5 caption and in §5, and make the appendix report the same quantity (or state the difference plainly).

**M3. "About 678 days" and "about 447 days" are extrapolations stated with false precision, and the conclusions drop the caveat.**
- First-order upwind 1%: the projection uses the last observed order, p = 0.81. The observed order is still rising (0.45 → 0.66 → 0.73 → 0.81) toward the formal 1. With p = 1 the same formula gives about 9.5 million cells and **about 82 days**, not 678. With p = 0.81 it needs 27 million cells and about 41 GB.
- Reactor: α = 1.53 (fit) vs 1.76 (two finest) moves the answer from 447 to about 1,540 days. The projection needs about 118 million sector cells.
- Table 5 marks both as projected, and §4.1 says "if the observed order held". But the abstract ("1% would take an estimated 447 days") and the Conclusions ("first-order convection would need about 678 days") read as measurements.

*Fix:* round to order of magnitude ("months to years, projected"), give the sensitivity (p → 1 gives about 3 months), and keep "projected, if the observed order and cost growth held" wherever the number appears (abstract, Conclusions, Fig. 6).

**M4. The first-cell ladder does not isolate the first-cell height, and the explanation offered is untested.** In the hp_W ladder the in-plane cell counts are fixed (28/57/45). `meshes.halfdisc` → `seg_grading` therefore raises the cell-to-cell growth rate as the first cell shrinks:

| Run | First cell | Growth rate | Cells within 50 µm | Cells within 100 µm |
|---|---|---|---|---|
| W0 | 6.0 µm | 1.114 | 6 | 9 |
| L1 | 4.24 µm | 1.122 | 7 | 11 |
| W4 | 1.5 µm | 1.147 | 12 | 17 |

At Pr = 5.45 the thermal resistance sits in about y⁺ < 5–10, roughly 50–100 µm here. The ladder therefore doubles the resolution of the conductive and buffer layer while thinning the first cell, and the 4.2% rise may come from that, not from "the first-cell height" or from "k–ω SST sets ω at the wall from the first-cell height", which no run tests.

The finding is plausible and real: Issue 28's agents saw the same drift of about 2% per halving. It is probably not an energy-solver artefact either:
- h comes from the global decay eigenvalue (ρc_pQλ/P), not from a wall gradient.
- The wall conductance (ν/Pr)·|S|/d is exact for a linear sublayer profile.
- Upwind convection of θ adds negligible error in a straight duct with no secondary flow.

But the attribution is overclaimed.
*Fix:* reword the abstract, §4.3 and the Conclusions to "the near-wall resolution (first cell and the cells within y⁺ ≈ 10)", and say that the ladder also changes the growth rate. Present the ω mechanism as a hypothesis, or drop it. Better, if time allows: add a ladder that keeps the growth rate fixed and adds wall-normal cells, or calibrate on a smooth pipe meshed the same way, as Issue 28's a3 did.

**M5. Using Fs = 1.25 for the jacket (p = 0.66) and the reactor (p = 0.98) is not checked by the cavity test, yet the paper generalizes from it.**
- The cavity test validates the GCI where p ≈ formal (second order, 17 of 18 covered). For the first-order triplets, 3 of 9 have p of 0.01–0.05 and GCIs of 634–5,504%, so they count as "covered" trivially.
- Roache's guidance keeps Fs = 1.25 for observed orders near the formal order. With p far below formal (2 for the jacket schemes), many practitioners use Fs = 3. That would make the jacket GCI about 13% and the reactor about 19%. Eça & Hoekstra (2014) would still allow 1.25 for 0.5 ≤ p < 2.1, so the choice is defensible, but it must be stated.
- "It can be trusted as a guide when the changes shrink steadily" (Conclusions) and "A GCI of 5% is then a sound target" rest on the cavity case only.

*Fix:*
- Report coverage as "17 of 18 second-order studies; all 9 first-order studies, three of them with orders near zero and GCIs above 600%".
- Add one sentence that the jacket and reactor run far below their formal order, where Roache advises a safety factor of 3 (GCI about 13% and 19%).
- Limit the Conclusions' "trusted" to orders near the formal order.

**M6. The live figure contradicts the paper.** The "Compare all" caption (`allcap` in `msh30.html`, from `meshcost_figs.py`) says "the 2D cavity and the **thin jacket slice reach 1%** in seconds to minutes". The jacket never got below 4.2% (21 min), and 1% is projected at 12 days (Table 5).
*Fix:* "the 2D cavity reaches 1% in seconds; the jacket slice is still about 4% off after 21 min, and the 3D reactor about 6% after 2.5 h."

**M7. Figure 1 states a cost per halving the results contradict.** The orange box (`meshcost_figs.py` line 82) says "2D: about 4 to 7 times the CPU time per halving of the cell size". Measured per halving in 2D: lu 80→160 ×10.7, 160→320 ×14.8; gw ×16.5; up ×15.5. The text says "about 13 times". Even the jacket's √2 steps cost ×2.3–3.2, which is ×5–10 per halving.
*Fix:* "2D: about 10 to 15 times per halving at these sizes (4^α with α ≈ 1.8–2.1); 3D: more."

**M8. The desktop memory estimate for the jacket is wrong by a large factor.** Table 6 gives 0.7 GB for hp_L4, from "1.5 kB per cell + 0.3 GB". But the jacket stopping rule runs the Python temperature eigen-solve (`jacket/thermal.py`, SciPy `splu`) after every 250 iterations. I measured **1.98 GB peak RSS** for that solve on hp_L3 (128,776 cells, 26 s). hp_L4 has twice the cells and LU fill-in grows faster than linearly, so expect roughly 4–6 GB. For the reactor, snappyHexMesh at about 1.3 million cells also usually needs more memory than the solver.
*Fix:* measure or bound the thermal-solve memory and give it in Table 6 (or a note), and add a snappyHexMesh margin for the reactor. The caption already says the memory figures are estimated; keep that.

## Minors

1. **§4.1, cost fit range.** "as cells to the power 1.8 … and 2.1 …, above 160² cells per side": the fit (`cost_fit`) uses 80², 160² and 320². Say "for 80² and finer".
2. **Fig. 6 alt text** says "the first-order cavity needs hours for 10%". Table 5 says 11 min for 10% (5.8 h is the 5% value). Fix it to "minutes for 10%, hours for 5%".
3. **Fig. 2 alt text**: the first-order line "stays above 5% beyond a quarter of an hour". The last point is 13.7 min. Say "to about a quarter of an hour".
4. **Jacket CPU times include a fixed 1,000-iteration confirmation window** from the stopping rule (5 monitors, 1,250 iterations minimum). h settled to 0.01% by 500 iterations on Lm1–L1 and W4 (Lm1 13 s, reported 29 s; W4 49 s, reported 121 s), and by about 1,250 iterations on L3 (807 s, reported 1,252 s). This flattens the jacket's cost growth (α) and enters every jacket row of Table 5. §3.4/§7 mention stopping rules in general. State this effect explicitly, or add the time-to-settle. The same applies, less strongly, to the cavity's strict 10⁻⁸/10⁻⁹ residual rule, which costs more on fine meshes and so raises α.
5. **"Every time quoted is … the ExecutionTime that OpenFOAM writes"** and **"All runs used OpenFOAM v1912"**: the temperature CPU column is Python/SciPy `process_time` of Issue 26's own eigen-solver (`thermal.py`, first-order upwind convection), not OpenFOAM. Say so in §3.2 and §3.4, and in Table 1 ("temperature solved after the flow by a separate periodic eigen-solve").
6. **Safety factor citation**: "The factor 1.25 is a safety factor for three-mesh studies [Roache 1994]". Roache (1994) proposed Fs = 3. The value 1.25 for three or more grids came later (Roache 1997, *Annu. Rev. Fluid Mech.* 29, 123–160; Roache 1998 book) and is adopted by Celik et al. (2008). Cite Celik for 1.25, or add Roache 1997/1998. The `gci.py` docstring repeats the same attribution.
7. **Prediction test** ("predicted the finest within 0.043% … 0.017%") tests only the next step. With slow orders the extrapolated limit itself moved (jacket ext 6,349 → 6,084 → 6,128 over successive triplets). Add half a sentence so readers do not read it as validating φ_ext.
8. **Live figure, jacket view (1280 px)**: the highlight label "32k cells · 2.5 min · 6.7%" is drawn on top of the line and points (it overlaps the series). Offset it or give it a white halo. Number formats in the notes (for example "CPU 1.2 min", "17.9 min", "28.8 min", "16.92%") differ from Tables 2–4 ("73 s", "18 min", "29 min", "16.9%"). Use the paper's `ct()`/`pc()` rounding.
9. **Live figure, reactor and jacket drawings** are schematic. The reactor nr × nt grid numbers (32×28 … 60×56) do not come from the Issue 24 mesh, and the jacket is drawn as a polar grid, not the real four-block O-grid. The reactor caption says the drawing is schematic; add the same to the jacket caption.
10. **PDF layout**: pages 4 and 12 are about two-thirds empty. Table 1 and Figure 5 are pushed whole to the next page. This is acceptable, but consider letting Table 1 break, or moving the Fig. 1 block.
11. **Orphan figure files**: `content/journal/figures/<slug>/fig3-accuracy-per-hour.svg` and `fig4-gci-coverage.svg` are left over from an earlier numbering and are referenced nowhere. Delete them before commit.
12. **`desktop/run_desktop.sh`**: every step is piped through `tee` without `set -o pipefail`, so a failed Python step does not stop the script, and it still logs "done". Add `set -o pipefail`.
13. **Download**: the zip ships no solver logs (`CASE_FILES` omits `log.simpleFoam*`/`log.seg*`), so a reader cannot recheck the CPU times or residuals that the paper says are "the solver's own". Add the gzipped logs (they are small), or say that they are not included. `verify_numbers.py` in the zip fails outside the site repository, as its README note says; fine.
14. **Desktop OpenFOAM version**: Ubuntu 20.04 and 22.04 ship the `openfoam` v1912 package, but newer releases ship later versions. Say "Ubuntu 22.04 (WSL) or earlier" or name the package version, since results and ExecutionTime may differ by version.
15. **§4.2 wording**: four of the nine wall-packed triplets had true/GCI ratios of 0.91–0.99. That is "covered", but only just, which is worth a clause: at Fs = 1.25 the band was barely wide enough.

## Desktop package: dry-run findings

- **Paths and commands**: `cd ../meshcost`, `../stirred`, `reactor_xfine.py` (writes `stirred/cases/pbt_xfine`; I ran it in the clean unzip and it wrote the case) and `collect.py` (`WANT` paths, small files only) are all correct.
- **Resumability**:
  - The cavity runs restart from latestTime. Up to 2,000 iterations are lost on interruption, and their CPU still counts.
  - The jacket runs restart from monitor.json.
  - The reactor runs use Issue 24's resumable `run.py`.
- **CPU time estimates** follow the cost ratio of the two finest meshes and are labelled as estimates.
- **Memory**: see M8.
- **Labelling as pending**: the paper says plainly that these runs had not been made and does not depend on them. Table 6 holds predictions only, and the `DESKTOP` text switches when results arrive.

## Verdict

**FAIL: no blockers, eight majors.** The numerical evidence is sound. Every number traces to `results.json`, which reproduces from the case files. My reruns match iteration counts exactly and values to 10⁻⁵, and the GCI arithmetic and references are correct. The failures are in what the text and figures claim:
- M1 is a false comparison.
- M6 and M7 are figure statements that contradict the data.
- M2 and M3 are inconsistent and over-precise cost projections.
- M4 is an over-attributed first-cell mechanism.
- M5 is a generalization of GCI trust beyond the case that tested it.
- M8 is an under-estimated desktop memory figure.

All of these are text, figure or caption fixes, apart from optional extra runs for M4. Once they are made, the paper can pass.

---

## Confirmation pass, 2026-12-05

I reran everything from a fresh scratch copy (`/tmp/rt30/repo2`) and a fresh clean unzip (`/tmp/rt30/zip2`), on one core with one solver at a time. Nothing in the worktree was edited except this file.

### Rerun results

- **Shared outputs:**
  - `summarise.py`: `results.json` rebuilt identical.
  - `verify_numbers.py`: **66 of 66** checks pass.
  - `build.py paper_v106_i30`: paper JSON byte-identical (4,192 words, 16 references).
  - `make_zip.py`: zip byte-identical.
- **Clean unzip** (583 files, now with 66 solver logs): `python3 -I meshcost/summarise.py` rebuilds `results.json` identical to the repo's. The appendix script in the zip is the same as `assets/journal/code/meshcost_appendix.py`.
- **New jacket rerun, hp_G0** (written by `halfpipe.py write` from the clean zip, run with `jacket/run.py`):
  - 29,440 cells, converged at 1,250 iterations, no skipped solves.
  - Nu 464.18, the same as the paper's 464.178.
  - CPU 127 s against 112 s, within the stated noise.
- **M4, independent mesh check** (wall-normal edge of the core block, read from the shipped `polyMesh/points`):

  | Run | First cell | Growth rate | Cells within 50 µm | Cells within 100 µm |
  |---|---|---|---|---|
  | G0 | 6.00 µm | 1.1223 | 6 | 9 |
  | L1 | 4.24 µm | 1.1223 | 7 | 11 |
  | G2 | 3.00 µm | 1.1223 | 9 | 14 |
  | G3 | 2.12 µm | 1.1223 | 11 | 16 |
  | G4 | 1.50 µm | 1.1223 | 14 | 19 |
  | W4 (counts fixed, for comparison) | 1.50 µm | 1.1465 | 12 | 17 |

  The growth rate really is fixed, and the near-wall counts are as stated ("6 to 14", "6 to 12"). h rises from 5,634.5 to 5,882.3 W/m²K, **+4.4%**, confirmed.
- **M8, memory:**
  - `mem.json` gives 0.44, 0.92 and 2.03 GB for the temperature solve on L1–L3.
  - My earlier independent measurement on L3 was 1.98 GB, which agrees.
  - Scaling L2→L3 (exponent 1.13) gives 4.3–4.4 GB at level 4. Table 6's 4.3 GB is right.
- **M2, single projection method:** the appendix script reproduces Table 5 exactly.
  - Jacket 1%: 558.7 h = **23.3 days**.
  - Reactor 1%: **1,537.3 days**.
  - Reactor 5%: 6.5 h, the same as Table 5's 23,534 s.
- **M3 ranges, recomputed by hand:**
  - First-order 1%: 604 days at p = 0.81 with two-finest α = 1.98, 74 days at p = 1, 6.0 years at the upper end of the spread.
  - Jacket: 5–23 days.
  - Reactor: 447 days to 4.2 years.

  All match Table 5.
- **M5 numbers:** GCI at Fs = 3 is 13.3% for jacket h, 3.5% for jacket Δp and 19.1% for reactor Np. Coverage is 17 of 18 second-order studies and 9 of 9 first-order (three with p ≈ 0). The new count "five of nine wall-packed studies at 90–99% of the GCI" is correct; my m15 said four, which was wrong.
- **Roache (1997)**, *Annu. Rev. Fluid Mech.* 29, 123–160: confirmed by Crossref (doi 10.1146/annurev.fluid.29.1.123) and cited for the 1.25 factor. Roache (1994) is now cited for Fs = 3. Both are correct.
- **Headless check at 1280 and 390 px:**
  - No console errors or page errors.
  - It animates by itself, and keeps animating after a pick and in "Compare all".
  - Smallest rendered text is 11.1 px, with no overflow.
  - KaTeX: 0 errors and no raw TeX.
  - All six tables span the column (778 of 780 px).
- **PDF:**
  - 21 pages; the last page has the references and "How to cite", so it is not blank.
  - No raw TeX, no placeholders, no "Drawn by", no promo.
  - Tables are uncut, and Table 5's range text wraps cleanly.

### Status of each finding

| ID | Status | Evidence |
|---|---|---|
| M1 | **Fixed** | The text now reads "the 160² wall-packed mesh, 0.11% off in 61 s, nearly matched the 320² uniform mesh (0.09%, 18 min) at an eighteenth of its CPU time" (1,076.95 / 60.65 = 17.8). |
| M2 | **Fixed** | One method throughout: the two-finest α and the finest order, with the target as the error against the extrapolated value. §5, Table 5, Table 6 and the appendix agree, and the appendix reproduces Table 5. |
| M3 | **Fixed** | Projections are given as orders of magnitude with spreads. The abstract and Conclusions say "years" and "months to years", always with "on projection". |
| M4 | **Fixed** | The new fixed-growth-rate ladder is real and checked, and the rise (+4.4%) matches the counts-fixed ladder (+4.2%). The text now credits "the resolution next to the wall" and says plainly that these runs cannot separate the first cell from its neighbours or show which part of the model causes the drift. The ω claim is gone. |
| M5 | **Fixed** | 17 of 18 second-order studies, with the first-order caveat stated. GCIs at Fs = 3 are given for the jacket and reactor. The Conclusions now limit the trust to orders near the formal order. |
| M6 | **Fixed** | The live caption now says the jacket "is still about 4% off after 21 min". |
| M7 | **Fixed** | The Figure 1 box (SVG regenerated) now says "2D cavity: about 10 to 15 times … per halving; 3D reactor: 5 times for 2.5 times the cells". |
| M8 | **Fixed** | The Table 6 jacket memory is 4.3 GB from measured peaks. The reactor is marked "solver only", with a note to allow at least twice as much for snappyHexMesh. |
| m1 | Fixed | "fitted over the 80², 160² and 320² meshes" |
| m2 | Fixed | Fig. 6 alt text: "minutes for 10% and hours for 5%" |
| m3 | Fixed | Fig. 2 alt text: "up to about a quarter of an hour, its last point" |
| m4 | Fixed | Confirmation window explained; Table 3 adds the settled CPU in brackets. I spot-checked these against `monitor.json`: Lm1 6 s, L0 24 s, L1 34 s, L2 3.4 min, L3 13 min, all correct. |
| m5 | Fixed | Table 1, §3.2 and §3.4 say the temperature solve is a Python/SciPy eigen-solve timed with process time. |
| m6 | Fixed | 1.25 is credited to Celik / Roache 1997, and 3 to Roache 1994 |
| m7 | Fixed | "That tests the next step only; the extrapolated limit itself moved from 6,349 to 6,084 to 6,128" |
| m8 | Fixed | Label has a white halo (`paint-order: stroke`). It now reads cleanly over the line. Note formats now match the tables (73 s, 18 min, 63 s, 29 min, 16.9%). |
| m9 | Fixed | The jacket caption now says the drawing is schematic, not the real four-block mesh |
| m10 | **Not fixed (accepted)** | Page 4 is still mostly empty, because Table 1 is pushed to page 5. This is cosmetic only and does not block. |
| m11 | Fixed | The orphan `fig3-accuracy-per-hour.svg` and `fig4-gci-coverage.svg` are removed |
| m12 | Fixed | `set -eo pipefail` in `run_desktop.sh` |
| m13 | Fixed | 66 gzipped solver logs are now in the zip |
| m14 | Fixed | README states which Ubuntu releases ship the v1912 package and that newer releases ship newer versions |
| m15 | Fixed | "five of the nine wall-packed studies … only just wide enough" (correct count) |

### New, minor, from the fixes (not blocking)

- **n1.** In §4.3, "GCIs of 13% and 4%": the Δp value is 3.54%, which `pc(…, 0)` rounds to "4%". Prefer "3.5%". Also, Δp converged at p = 1.15, so "an order this far below 2" fits h (0.66) better than Δp. Optional rewording: "13% for h and 3.5% for Δp".
- **n2.** The appendix script gives a raw Python traceback (`ValueError`) if a mesh argument has only two fields. A friendly message would help. Cosmetic.

### Verdict

**PASS: no blockers, no open majors.** All eight majors are fixed and confirmed by reruns. 14 of the 15 minors are fixed, and m10 (PDF white space) is accepted as cosmetic. Two new cosmetic nits (n1, n2) are optional. Nothing the fixes changed broke a rebuild, a check, the live figure or the PDF.


## Note (2026-12-06)

Renumbered from Issue 30 to Issue 31 at integration; content unchanged.
