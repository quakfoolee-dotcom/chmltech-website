# Red team: Chmltech Online Journal Vol. 106, Issue 26, "Heat Transfer in Plain, Dimple and Half-Pipe Jackets: CFD Against the Correlations"

Reviewed 2026-12-02, worktree `/home/claude/cw-jacket` (branch `journal-v106-i26`). All checks ran in scratch copies
(`/tmp/rt26`, `/tmp/rtcases`, `/tmp/mz`). I edited none of the builder's files.

## What was checked and found correct

- **Build:** rebuilding `paper_v106_i26` in scratch gives a JSON that is byte-identical to the committed one, and build.py reports OK.
- **Inputs:** `jacket.py` imports the vessel, flow, temperatures, resistances, coefficients and velocities from
  `sizing_jacket_article.py`. `post_values.json` matches the live import exactly.
- **Recomputed by hand, all match results.json to rounding:** water Pr; channel geometry (259 mm pitch, Dh 83.8/50.6/16.0 mm,
  Re 31,221/90,645/17,892); Petukhov f; Gnielinski and Dittus–Boelter h (1,447/1,309, 5,986/5,087, 4,673/4,392);
  curvature factors (1.122, 1.075); Lehrer 762 W/m²K (same algorithm as ht 1.2.0 `conv_jacket.Lehrer`, vs = Q/(H δ));
  the pipe check (Nu 752/622, f 0.0166); fin efficiencies (99/94/93%) and effective shares; U (333/398/394); capacities
  (168/195/193 kW) and batch times; the post's rows (300/366/395 W/m²K, 154/182/194 kW). Dimple f_dp 0.0744 = 2 Dh (dp/dz)/U².
- **h from the solved fields:** h = ρ cp Q λ / P is the mixed-cup (flux-weighted) coefficient. The area mean of local
  flux over flux-weighted bulk θ agrees to 0.04% on every case. My own 2D eigen-solver on plain_fine's U and ν_t
  (axial diffusion neglected) gives h = 1,488.26 W/m²K, the same as the paper. Heated perimeters are right: 0.259 m, ID 0.0828 m, and the
  dimple vessel area net of the post footprints.
- **Reruns:** `post.py` on plain_fine and halfpipe_fine reproduces post.json bit for bit. A fresh solver run of
  plain_coarse in scratch (46 s CPU) reproduces Nu 194.744 and f 0.022828 exactly. No logs contain a zero-iteration solve.
- **Model zip:** a clean unzip to /tmp, then `summarise.py`, rebuilds results.json identical to the repo copy. It also does so with
  `iapws` blocked, using the frozen properties. `jacket_appendix.py` runs: 1,491/5,812/5,836 W/m²K, U 333/394/398, Q 168/193/195 kW.
- **Page at 1280 and 390 px:** no console errors or failed requests; 4 KaTeX equations, no katex-error elements; tables and figures fill the
  column (on mobile they sit in swipe wrappers); no "Drawn by"; Canadian spelling; Vancouver.
- **References:** Crossref matches the authors, title, journal, volume, issue and pages of Piper 2016 (IJHMT 94, 516–527), Piper 2017 (IJTS 120,
  459–468), Winterton 1998 (IJHMT 41(4–5), 809–810), Petukhov 1970 (Adv. Heat Transfer 6, 503–564), Lehrer 1970
  (I&EC PDD 9(4), 553–558), Stein & Schmidt 1993 (Forsch. Ing. 59(5), 73–90), Li 2011 (CJChE 19(2), 253–261),
  Li 2022 (Appl. Sci. 12(14), 7179), Patankar 1977, Menter 1994, Launder & Sharma 1974, Kays 1994, Wagner & Pruß 2002
  and Celik 2008. Li 2011 is laminar with Dean-number effects, as stated; Li 2022 is turbulent (RNG k–ε, Re 12,000–24,000).
  ht has both Lehrer and Stein_Schmidt. The Garvin title, CEP and April 2001 are confirmed on the AIChE page; pages
  are behind the paywall. Bondy & Lippa 1983 is not cited in the paper.

## Findings

| ID | Severity | Location | What is wrong | Evidence | Exact fix |
|---|---|---|---|---|---|
| M1 | major | Live Figure 6, `assets/js/jkt26.js` `loop()` | The figure only animates for the dimple "Speed and tracers" view. On load it shows a static plain-jacket field for 7 s. When the reader picks the plain jacket or the half-pipe, or any non-speed field, it freezes completely. That breaks the house rule (runs and loops on its own, fluids drawn as flow) and the brief's check ("picking a jacket keeps it animating"). It also has no "Compare all" view. | Playwright canvas hashes 700 ms apart are identical on load and for plain, halfpipe and dimple/Local h, at both 1280 and 390 px. `loop()` calls `draw()` only when `jacket==='dimple' && field==='speed'`. | Animate every view. For the cross-sections, keep the colour field and add moving flow: for example, streamwise streaks or a thin side-view strip whose tracer speed follows the solved u/ū profile (or animated contour shimmer), with `draw()` called on every frame. Add a "Compare all" tab that shows the three sections side by side, still animating. |
| M2 | major | §3.2–3.3, Table 2 ("Largest final residual"), RESULTS.md | The convergence state is not honestly explained. (a) In the straight channels the listed 3×10⁻² and 2×10⁻² are the normalized residuals of the cross-flow components Ux, Uy and p, which are about zero in a linear-eddy-viscosity straight duct. Uz, k and ω are about 1e-11. A reader sees 3×10⁻² and concludes the run is unconverged. (b) In dimple_fine, Ux and Uy (real flow components around the posts) sit flat at 0.12–0.17 from iteration 250 to 1,500 and never fall. dimple_medium reaches 7.5e-5. The driving dp swings between segments (1,874–1,899 Pa/m, a 1.4% band, slow drift within segment 6). The "0.1% over 1,000 iterations" test compares only two end points, which happened to agree (1,875.3 vs 1,874.5). (c) The values are *initial* residuals at the last iteration, not "final residuals". | `cases/*/monitor.json` residuals; `dimple_fine/log.seg006` pressure gradient samples; `run.py converged()` compares `mon[-5]` and `mon[-1]` only. | Rename the column "Largest initial residual, last iteration". Add: "In the straight channels the large values belong to the cross-flow velocity components, which are near zero; the axial velocity, k and ω residuals are below 10⁻¹⁰. On the finest dimple mesh the cross-flow residuals stayed near 0.15 and the pressure gradient wandered within ±0.7% between segments (Nu within ±0.04%), a sign of weak unsteadiness that the steady solver cannot remove. Its Nu is a converged mean, but its pressure gradient carries about ±1%." Optionally test the spread over all five monitor points, not just the end points. |
| M3 | major | Abstract, §6 last paragraph, Conclusions bullet 4 | "The solved coefficients carry an uncertainty of about ±10%" is applied to all three jackets. The number is the RSS of the half-pipe's GCI (6.1%) and its model change (8.2%) alone. For the dimple cell there is no GCI (two meshes, +4.9%), no second model, wall functions on the posts, the unsteadiness in M2 and first-order upwind in the 3D thermal solve. The pipe check shows a further +5% bias against Gnielinski, on the medium mesh only, and the mesh trend implies more on finer meshes. | MS.dimple two_level; SM only for halfpipe_medium; VAL dNu_gn +5.1%. | Restrict ±10% to the plain and half-pipe channels. For the dimple say: "uncertainty not quantified; at least the 5% mesh change plus an unchecked model uncertainty, so treat ±20% as a minimum." Change the abstract and conclusions to match. |
| M4 | major | §5 dimple paragraph, Abstract ("conservative, by a factor of 2.33 for the dimple jacket"), title "Against the Correlations" | The dimple CFD is compared only with smooth-channel Gnielinski and Dittus–Boelter. No dimple or pillow-plate correlation is evaluated, although Garvin (2001) and Piper et al. (2017) are cited for exactly that and Piper 2017 publishes design equations. The headline 2.33× result for the dimple therefore rests on one idealized, unvalidated cell (cylindrical posts, uniform 8 mm gap, rows aligned with the flow, which gives the fast bypass lanes seen in Fig. 5). | Table 3 dimple row; Fig. 5a lanes. | Evaluate at least one dimple or pillow-plate correlation (Piper 2017 equations, with its geometry-validity limits stated) and put it in Table 3 and Fig. 6. If none applies, say so. Reword the abstract: "…the solved dimple cell is 2.33 times the post's value, but this idealized cell is not validated against a dimple correlation or measurement." |
| M5 | major | `jacket_appendix.py` (`CFD_OVER_GNIELINSKI`, `cfd_correction=True` default); Appendix text | The appendix applies the paper's dimple ratio of 1.246 to "your own vessel" by default. The paper itself says the dimple result "should be read as indicating the order of the enhancement rather than as a design value for any particular jacket". The plain and half-pipe ratios (1.028, 0.969) are also specific to one Re and geometry. | Appendix script lines 15, 44–52. | Default `cfd_correction=False`. Set the dimple ratio to 1.0 unless the user opts in, with a comment that it holds only for the paper's cell (15 mm posts, 60 mm pitch, 8 mm gap, Re ≈ 18,000). State the same in the Appendix paragraph. Rebuild the zip and the page. |
| M6 | major | §5 curvature paragraph, callout, Conclusions bullet 2 | "The factor is likely to overstate it, so it is better treated as an upper bound" has no source and the paper does not test it: the solved channels are straight. Turbulent helical-coil correlations (e.g. Schmidt 1967; Mori & Nakayama 1967) give an enhancement of the same order or larger at Dh/Dc ≈ 0.02–0.035. The claim becomes design guidance in the callout. | No reference attached; the only cited curvature study (Li 2011) is laminar. | Replace it with: "Curvature was not solved here. The 1 + 3.5 D/Dc factor (Kern) adds 8% and 12%; leaving it out, as the straight-channel CFD does, is conservative." Change the callout and the conclusion so they no longer call it an upper bound. |
| m1 | minor | §5 paragraph 2 "[@winterton]" | Winterton (1998) traces the origin and exponents of the Dittus–Boelter equation. It does not show that DB under-predicts against Gnielinski at Pr ≈ 5. | Content of Winterton 1998 (IJHMT 41, 809–810). | Cite Gnielinski 1976, or the paper's own comparison, for the under-prediction. Keep Winterton only for the form of the equation. |
| m2 | minor | §2 water properties, ref `iapws` | IAPWS-95 gives density and cp only. Viscosity and conductivity come from the separate IAPWS formulations (Huber et al. 2009, JPCRD 38, 101; Huber et al. 2012, JPCRD 41, 033102), which the `iapws` package implements. | iapws package uses the IAPWS 2008/2011 releases for μ and k. | Write "IAPWS-95 [@iapws] with the IAPWS viscosity and conductivity formulations [@huber09, @huber12]" and add both references. |
| m3 | minor | §3.4 "Gnielinski's correlation reproduces pipe data to within about 10% [@gnielinski]" | Gnielinski's own comparison is usually quoted as most data within about ±20%. "Under 10%" is the textbook (Incropera) wording. | Literature quotations; I could not confirm the original text online. | Use "within about 10 to 20%" or cite the textbook source for 10%. |
| m4 | minor | §3.2 | (a) "Putting Eq. (1) into the energy equation gives a generalized eigenvalue problem, Eq. (2)": Eq. (2) is the energy equation, not the eigenproblem. (b) "solved by inverse iteration with a sparse direct solver": dimple_fine has 122,808 cells (> DIRECT_MAX 60,000), so it used ILU-preconditioned GMRES. (c) "The first cell next to every wall was placed inside the viscous sublayer": the posts reach y⁺ 14.6. | thermal.py lines with DIRECT_MAX; results.json walls.posts.yplus_max. | (a) "…into the energy equation, Eq. (2), gives…". (b) "…with a sparse direct solver (ILU-preconditioned GMRES for the finest dimple mesh)". (c) "…next to every heated and shell wall…". |
| m5 | minor | §3.2/§8 | It is not discussed that the heated wall is held at a uniform temperature while Gnielinski and DB are used for both boundary conditions, or that first-order upwind convection in the 3D dimple thermal solve adds numerical diffusion. That diffusion may explain part of the +4.9% mesh change. | thermal.py docstring. | Add one sentence on each in Limits: UWT vs UHF changes turbulent Nu by under about 2% at Pr 5.5; upwind diffusion is a likely part of the dimple mesh sensitivity. |
| m6 | minor | §7 "almost cancelled by the 16% of wall left uncovered" | The uncovered 16% works as a 93%-efficient fin, so the effective loss is 1.2%. "16%" overstates it. | duty.halfpipe.area.effective = 0.988. | "…almost cancelled by the uncovered strips between turns, which, acting as fins, cost 1.2% of the area." |
| m7 | minor | Table 5 half-pipe U "(−0%)" | Sign formatting of −0.09% prints "−0%". | PDF text, page JSON. | Use one decimal when the rounded value is 0 ("−0.1%"), or print "0%". |
| m8 | minor | paper_v106_i26.py | Some numbers are typed, not computed: `pl_baf=f(6,0)`; `3.05` in `hp_pitch_gap`; "51 to 84 mm"; "20 mm long", "120 mm … 104 mm", "four posts"; "1,000, 2,500 and 5,000 W/m²K", "0.3 / 0.9 / 1.6 m/s", "50 to 100 mm", "2 in."; Fig. 1/3/5 alt texts "259 by 50 mm", "82.8 mm", "120 by 104". The values are correct today, but this breaks BRIEF's "every number computed". | Source lines 48, 351; BODY_T text. | Fill these from jacket.py, results.json and case.json (PJ_BAFFLE_T, HP_WALL, case L, W, post rows) through placeholders. |
| m9 | minor | §3.4 pipe check | The validation pipe stopped with its force balance at −2.0%, right at the criterion, and dp still drifting 0.38% per 1,000 iterations. It used only the medium mesh. The half-pipe's mesh trend (+4.9% to the extrapolated value) suggests the CFD sits further above Gnielinski on a finer mesh. | RESULTS.md: pipe_medium force balance −0.0199, dp drift 3.81e-3. | State the −2% balance and that the bias against Gnielinski is +5% on the medium mesh and likely larger after refinement. |
| m10 | minor | Dimple case | The actual bulk velocity through the section is 0.8946 m/s (Q/A). Re and the friction factor are quoted at 0.900 m/s. The h itself is consistent (it uses the actual Q). | post.json dimple_fine ub_check. | Note it, or scale Re and f with the actual flux (0.6%). |
| m11 | minor | Fig. 7 (dimple panel) | The "144.6" label is overlapped by the line ("144.δ"). | fig7-mesh-study.svg render. | Offset the label below and left of the point. |
| m12 | minor | Fig. 5 | The white post circles do not line up with the masked (null) cells: white staircase notches show on the upstream side of every post in both panels. | fig5-dimple-cell.svg render. | Draw the circles at the masked-cell centroid, or mask by distance to the drawn circle radius. |
| m13 | minor | Fig. 3 | Panels (a) and (b) span the 259 mm channel over a narrower width than panel (c) because of the colour bars, so the x positions do not line up between panels. | fig3-plain-channel.svg render. | Give (c) the same axes width (an empty colour-bar slot) or use a shared x-axis. |
| m14 | minor | References `garvin`, `li11` | Garvin has no volume, issue or pages: CEP April 2001 is vol. 97, no. 4, and pages could not be verified (AIChE paywall). Li 2011 has a DOI that is not given. | AIChE page; Crossref 10.1016/S1004-9541(11)60162-6. | Garvin: add "97(4)" and the pages once checked against a library copy. Li 2011: use https://doi.org/10.1016/S1004-9541(11)60162-6. |
| m15 | minor | §8 Limits | Not mentioned: the half-pipe arc and the dimple sheet are welded to the vessel and conduct heat as fins. Treating them as adiabatic is conservative. | case.py heated lists. | Add one sentence. |
| m16 | minor | PDF | Large blank areas after Table 1 (p. 4) and after Figure 1 (p. 5). | PDF page render. | Allow the table and figure to float, or keep the following paragraph with them. |

## Verdict

**FAIL**: no blockers. Six majors (M1 live figure static, M2 convergence and residual reporting, M3 ±10% applied to the
dimple, M4 dimple compared with no dimple correlation, M5 appendix applies the dimple ratio by default, M6 unsupported
curvature "upper bound"). All the numbers trace to the solved cases, and I found no arithmetic errors. The fixes are to text,
figure script and appendix defaults; no case needs to be solved again (M4 needs one correlation evaluation).

## Confirmation pass (2026-12-02)

Done in a fresh scratch copy (`/tmp/rt26b`, `/tmp/mz2`). I edited none of the builder's files.

**Rebuild and traceability**
- Rebuilding `paper_v106_i26` gives a JSON that is byte-identical to the committed one: 4,655 words, 28 references, OK.
- `results_md.py` reproduces the committed RESULTS.md, and the new placeholders (`dm_ubulk`, `dm_ubdiff`, `inlet_mm`, `dm_nposts`, `pl_L`, `hp_L`, baffle thickness) are traced there.
- The preview carries the new text.

**New references.** Checked against Crossref:
- Huber et al. (2009), *JPCRD* 38(2), 101–125, doi 10.1063/1.3088050: the authors, title, volume, issue and pages match.
- Huber et al. (2012), *JPCRD* 41(3), 033102, doi 10.1063/1.4738955: the authors, title, volume, issue and article number match.

| ID | Status | Evidence |
|---|---|---|
| M1 | fixed | The live figure has a fourth tab, "Compare all". Playwright compared canvas hashes three times 500 ms apart, at 1280 and 390 px. They change on a cold load. They also change after picking plain, dimple, half-pipe or Compare all, and after picking every field button (speed, temperature, local h). A picked view stays pinned after 9 s and keeps animating. There are no console errors, failed requests or page overflow. In the plain and half-pipe views, a side view along the flow shows tracers at the solved local speed. |
| M2 | fixed | The Table 2 column now reads "Largest initial residual, last iteration". The new paragraph's figures match the monitors: cross-flow components; axial, k and ω below 3×10⁻¹¹; dimple fine flat near 0.17 against medium 4×10⁻⁴; Nu within ±0.03%; dp 1,874–1,891 Pa/m after the first segment, ±1%; the end-point test is stated. |
| M3 | fixed | ±10% now applies to plain and half-pipe only. The dimple is "not quantified, at least ±20%", with the reasons, in the abstract, §6 and the conclusions. |
| M4 | fixed (accepted) | The text explains why Piper 2017 is outside its range (pillow plates, both walls inflated) and that Garvin could not be obtained. The abstract and conclusions now call the 2.33× cell idealized and unvalidated. |
| M5 | fixed | In the appendix, `cfd_correction=False` is the default and the dimple ratio needs `DIMPLE_OPT_IN = True`. The default run gives Gnielinski alone: 1,451 / 5,998 / 4,684 W/m²K. The script is identical in the paper listing, the download and the model zip, and the appendix paragraph says the same. |
| M6 | fixed | No "upper bound" remains. §5, the callout and the conclusions now say curvature was not solved and leaving the factor out is conservative. |
| m1–m4, m6, m7, m9, m10, m14, m15 | fixed | Winterton is re-cited for the form of the equation only. The IAPWS μ and k references are added. "10 to 20%". The Eq. (2), GMRES and wall-scope wording is corrected. Half-pipe loss is "1.2% of the area". "−0.1%". The pipe −2.0% balance and refinement bias are stated. The 0.895 m/s bulk velocity is stated. Garvin is given as 97(4), still with no pages (paywalled; acceptable). The Li 2011 DOI is added. The fin-conduction limit is added. |
| m5 | fixed | The uniform-temperature vs uniform-flux basis and the first-order upwind sentence are added to Limits. |
| m8 | fixed (residue) | The typed values now come from placeholders. Two harmless strings remain: "the design 0.9 m/s" in §4.3 and the post's "50 to 100 mm" range, which quotes the post. Not blocking. |
| m11 | fixed, with a new overlap | The dimple "144.6" label is now clear. But moving all labels below-left puts "199.6" (plain, medium) and "471.0" (half-pipe, medium) on top of their lines. See N1. |
| m12 | fixed | The Fig. 5 post circles now line up with the masked cells, with no notches. |
| m13 | fixed | The Fig. 3 panels share the x extent. |
| m16 | improved | The PDF was regenerated (26 pages, 00:12 UTC) with all the edits in it; the blank space after Table 1 is reduced. |

**Model zip.** A clean unzip, then `summarise.py`, rebuilds results.json identical to the repo copy. The solved-fields zip is intact (README regenerated).

**New issues from the edits**

| ID | Severity | Location | What is wrong | Fix |
|---|---|---|---|---|
| N1 | minor | Fig. 7 (plain and half-pipe panels) | The medium-mesh labels "199.6" and "471.0" sit on the connecting line. | Place each label on the side away from the line, for example above-left for the middle point, or use a white halo (path effect). |
| N2 | minor | Live Figure 6, Compare all readout (`jkt26.js` line 216) | The pressure gradient shows "13 / 1,874 / 364 Pa/m". The plain jacket is 12.5 Pa/m everywhere else. | Use the same rule as the single view: one decimal below 20 Pa/m. |
| N3 | minor | §4.3 | "the design 0.9 m/s" is typed. | Use `<<dm_v>>`. |

**Verdict after confirmation: PASS.** All six majors are fixed and nothing blocking remains. Three cosmetic minors (N1–N3) can be fixed before or after publication.
