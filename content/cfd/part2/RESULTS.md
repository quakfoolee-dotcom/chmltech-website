# CFD series Part 2: results and where each number comes from

Case: laminar flow over a backward-facing step, Re = U H / nu = 800 (U mean inlet velocity, H downstream channel height), Gartling (1990)
conditions (step H/2, domain 0 <= x <= 30, inlet u = 24 y (0.5 - y) on 0 < y < 0.5, no-slip walls, outlet p = 0 and zero-gradient U).
OpenFOAM v1912 simpleFoam, steady, laminar, `bounded Gauss linearUpwind grad(U)`, SIMPLEC (`consistent yes`), GAMG for p.
Stopping criterion (residualControl): U 1e-8, p 1e-6. Case files: `make_case.py`; run: `run.sh` (~8 min, serial);
post-processing: `post.py`, `export.py` -> `results.json` and `assets/data/cfd/part2/bfs.json`; this file: `make_results_md.py`.
Logs (trimmed to start and end) in `run_m/`, `run_f/`; solution directories deleted to keep the repo small.

**How separation and reattachment are read (V2, after red team M1):** zero crossings of the wall shear stress, from a second-order
wall gradient du/dd = (9 u1 - u2) / (3 h) through the wall (u = 0) and the two nearest cell centres, linearly interpolated in x
between cell centres (`post.points`). The first version used the sign of u in the wall cell (first order, 0.5 h off the wall);
on the fine mesh that reading differs by up to 0.066 H (most at the thin upper bubble's start), so the extraction itself
carries an uncertainty of a few hundredths of H.

| Quantity (article) | Value | Source |
|---|---|---|
| Fine mesh | 1200 x 80 = 96,000 cells, dx = 0.025 H, dy = 0.0125 H | `make_case.py run_f 1200 40` |
| Medium mesh | 600 x 40 = 24,000 cells | `make_case.py run_m 600 20` |
| Fine: iterations, final initial residuals Ux / Uy / p | 2363, 2.04e-09 / 9.98e-09 / 8.41e-09 (started from medium via mapFields) | `run_f/log.simpleFoam` |
| Medium: iterations, residuals | 1307, 3.00e-09 / 9.93e-09 / 1.09e-08 | `run_m/log.simpleFoam` |
| Lower-wall reattachment (fine / medium / Gartling) | 6.092 / 5.934 / 6.1 H (-0.13% / -2.72%) | second-order wall shear |
| Upper-wall separation | 4.772 / 4.542 / 4.85 H (-1.61% / -6.35%) | same |
| Upper-wall reattachment | 10.508 / 10.537 / 10.48 H (0.27% / 0.55%) | same |
| First-cell reading, fine (for comparison) | 6.078 / 4.838 / 10.452 H | `post.points_first_cell` |
| First-cell reading, medium | 5.907 / 4.669 / 10.428 H | same |
| Largest difference, fine, article "within 2%", "about 6%" | fine 1.61%, medium 6.35% | |
| Reattachment in step heights | 12.18 | low / 0.5 |
| Upper bubble max thickness | 0.18 H at x = 6.71 H | cells with u < 0 |
| Fastest backflow (rounded once in the article) | 0.2046 U at x = 4.76, y = -0.41 H; node grid 0.203 | min of u over fine cells |
| Backflow as share of peak speed | 0.137 (peak speed 1.497 U) | ratio |
| Pressure rise, inlet section (upper half, x = 0) to x = 20 H | 0.2034 rho U^2 | `export.py` (figure text "about 0.20") |
| Lowest pressure | at x = 0.01 H, -0.2312 rho U^2 relative to x = 20 H | `export.py` |
| Water example (Vancouver plant) | 10 mm inlet slot, 20 mm channel: U = 800 x 1.004e-6 m2/s (20 C) / 0.020 m = 4.02 cm/s | `cfd_part2_article.py` |
| Figure 3 wall shear | nu du/dd, d = distance from the wall: positive = downstream on both walls | `export.py` |
| Browser grid | 401 x 41 nodes, dx 0.05 H, dy 0.025 H, int16 / 20000, 129.0 KB | `export.py` |

Benchmark values and citation verified Nov 2026: Gartling, D. K. (1990), Int. J. Numer. Methods Fluids 11(7), 953-967,
doi:10.1002/fld.1650110704 (6.10, 4.85, 10.48 as reproduced in the MFIX-Exa backward-facing step tutorial).
Left of x = 0 the browser figure draws the imposed inlet profile, not solved data.
