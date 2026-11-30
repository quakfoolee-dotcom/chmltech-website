# CFD series Part 3: where every number comes from

Article: `post/the-cfd-mesh-why-the-same-problem-gives-different-answers` (source `content/articles/cfd_part3_article.py`, JSON `content/articles/the-cfd-mesh-why-the-same-problem-gives-different-answers.json`).

## Reproduce
```bash
source /usr/share/openfoam/etc/bashrc            # OpenFOAM v1912 (Ubuntu package openfoam 1912.200626)
python3 content/cfd/part3/run_cases.py           # writes cases/<mesh>, runs blockMesh, checkMesh, simpleFoam; writes runs.json (~2 min total, one core)
python3 content/cfd/part3/post.py                # results.json + assets/data/cfd/part3/*.json
python3 content/articles/cfd_part3_article.py    # article JSON
python3 content/cfd/part3/preview.py && python3 content/cfd/part3/check.py   # preview + headless check (port 8733)
```
Solver time directories and polyMesh are git-ignored (rerun to regenerate); `log.simpleFoam.excerpt` keeps the start and end of each solver log.

## Case
Lid-driven square cavity, side 1 m, lid 1 m/s, ν = 0.001 m²/s, Re = 1000. 2D (one cell deep, `empty` front/back).
simpleFoam, laminar, steady; `bounded Gauss linearUpwind grad(U)` for convection, linear Laplacian, SIMPLEC (`consistent yes`), U relaxation 0.9;
stopped by `residualControl` p < 1e-8, U < 1e-9 (all six runs report "SIMPLE solution converged"). GAMG for p.

## Runs (`runs.json`, measured)
Run time = solver CPU time (OpenFOAM `ExecutionTime`, last line of each log), read by `post.py`; rounded once there (`cpu_txt`, used by both article and figure).
Wall-clock time is recorded but not used: the workspace is shared, so it includes waiting for other jobs (u160: 114 s wall vs 86.67 s CPU).
| Mesh | Cells | Iterations | CPU time, s | Final Ux / p residual | Max aspect | Max non-orth |
|---|---|---|---|---|---|---|
| u20 | 400 | 606 | 0.25 | 8.6e-10 / 8.4e-10 | 1 | 0 |
| u40 | 1,600 | 653 | 0.91 | 8.6e-10 / 1.6e-9 | 1 | 0 |
| u80 | 6,400 | 1,232 | 6.29 | 9.1e-10 / 1.8e-9 | 1 | 0 |
| u160 | 25,600 | 3,231 | 86.67 | 9.3e-10 / 1.6e-9 | 1 | 0 |
| g40w (fine at walls) | 1,600 | 571 | 0.79 | 7.1e-10 / 2.0e-9 | 4 | 0 |
| g40c (fine in middle) | 1,600 | 780 | 1.13 | 9.0e-10 / 1.0e-9 | 4 | 0 |
A 320 × 320 mesh was planned and dropped: projected ~20 min, over the brief's per-run limit.

## Extracted quantities (`post.py` → `results.json`)
Centreline values: linear interpolation between the two cell columns (rows) either side of x = 0.5 (y = 0.5); extremum by a parabola through the extreme sample and its neighbours.
| Mesh | u_min (m/s) @ y | Error u_min | Error v_max | Error v_min | RMS vs Ghia u (m/s) |
|---|---|---|---|---|---|
| u20 | −0.31910 @ 0.2379 | −17.88% | −21.38% | −24.41% | 0.0682 |
| u40 | −0.37123 @ 0.1934 | −4.46% | −5.31% | −7.31% | 0.0264 |
| u80 | −0.38362 @ 0.1756 | −1.27% | −1.45% | −1.74% | 0.0059 |
| u160 | −0.38723 @ 0.1726 | −0.34% | −0.39% | −0.44% | 0.0031 |
| g40w | −0.37678 @ 0.1805 | −3.03% | −3.18% | −3.01% | 0.0076 |
| g40c | −0.34973 @ 0.2268 | −9.99% | −13.86% | −17.83% | 0.0661 |
Errors are of the magnitude against the benchmark (negative = too weak).

## GCI (Celik et al. 2008, r = 2, meshes 160/80/40; last column by magnitude, negative = too weak)
| Quantity | p | φ_ext | GCI_fine | Ref inside band | φ_ext vs ref |
|---|---|---|---|---|---|
| u_min | 1.777 | −0.388724 | 0.481% (±0.00186) | yes | +0.040% |
| v_max | 1.865 | 0.376990 | 0.504% (±0.00189) | yes | +0.012% |
| v_min | 2.096 | −0.526841 | 0.499% (±0.00262) | yes | −0.045% |
Coarse triplet 80/40/20: p = 2.07, 2.06, 1.62, monotone.
Cost: 80 → 160: CPU time × 13.78, iterations × 2.62, CPU time per iteration × 5.25, CPU time ∝ cells^1.89.
Graded meshes: growth ratio 4^(1/19) = 1.0757 per cell in each half.

## External values (cited in the article)
- Botella & Peyret (1998), Computers & Fluids 27(4) 421–433: u_min −0.3885698 at y 0.1717; v_max 0.3769447 at x 0.1578; v_min −0.5270771 at x 0.9092. Values checked against the table in Marchi, Suero & Araki (2009), J. Braz. Soc. Mech. Sci. Eng. 31(3) 186–198 (fetched Nov 29, 2026) and the Leotoffoli/cfd-lid-driven-cavity repository.
- Ghia, Ghia & Shin (1982), J. Comput. Phys. 48 387–411, Table I Re = 1000 u profile (17 points; checked against the ivan-pi GitHub gist transcription and two points in Marchi 2009); extrema −0.38289 @ 0.1719, 0.37095 @ 0.1563, −0.51550 @ 0.9063 (from Marchi 2009 Tables 11–13).
- Roache (1994) J. Fluids Eng. 116 405–413; Celik et al. (2008) J. Fluids Eng. 130 078001: GCI formulas, Fs = 1.25.
- Pope (2000) Turbulent Flows: viscous sublayer y+ < 5, log-law region y+ > 30 (general statement, no number computed from it).
- checkMesh thresholds (non-orthogonality 70°, skewness 4): OpenFOAM defaults. Growth ratio 1.2–1.3 stated as a rule of thumb.

## Not computed / stated as judgement
- "one 3D refinement step typically costs ten times the computer hours or more": reasoning from 8× cells plus the measured superlinear growth; stated as typical, not measured.

## Red team round 1 (content/cfd/redteam/part3.md): fixes
F1 CPU time throughout · F2 non-orthogonality vs face normal · F3 GCI band on the 160 × 160 result, extrapolated value as its own ring · F4 profile legend lower right ·
F5 magnitude sign convention · F6 peak-reading sensitivity sentence (red team spline: p ±0.1, φ_ext 0.02%) · F7 one rounding in post.py · F8 "recommends" · F9/F10/F11 wording ·
F12/F13 Figure 1 as a 2 × 2 grid (fits 380 px) · F14 Compare-all readout label · F15 Figure 2 markup, alt texts and Ghia point count generated from results.json.
