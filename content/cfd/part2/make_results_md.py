"""Writes RESULTS.md from results.json: every number the Part 2 article quotes and where it comes from."""
import json
r = json.load(open("results.json")); F, M, G = r["fine"], r["medium"], r["gartling"]; fc, mc = F["first_cell"], M["first_cell"]
shift = max(abs(F[k] - fc[k]) for k in ("low", "up_s", "up_r"))
md = f"""# CFD series Part 2: results and where each number comes from

Case: laminar flow over a backward-facing step, Re = U H / nu = 800 (U mean inlet velocity, H downstream channel height), Gartling (1990)
conditions (step H/2, domain 0 <= x <= 30, inlet u = 24 y (0.5 - y) on 0 < y < 0.5, no-slip walls, outlet p = 0 and zero-gradient U).
OpenFOAM v1912 simpleFoam, steady, laminar, `bounded Gauss linearUpwind grad(U)`, SIMPLEC (`consistent yes`), GAMG for p.
Stopping criterion (residualControl): U 1e-8, p 1e-6. Case files: `make_case.py`; run: `run.sh` (~8 min, serial);
post-processing: `post.py`, `export.py` -> `results.json` and `assets/data/cfd/part2/bfs.json`; this file: `make_results_md.py`.
Logs (trimmed to start and end) in `run_m/`, `run_f/`; solution directories deleted to keep the repo small.

**How separation and reattachment are read (V2, after red team M1):** zero crossings of the wall shear stress, from a second-order
wall gradient du/dd = (9 u1 - u2) / (3 h) through the wall (u = 0) and the two nearest cell centres, linearly interpolated in x
between cell centres (`post.points`). The first version used the sign of u in the wall cell (first order, 0.5 h off the wall);
on the fine mesh that reading differs by up to {shift:.3f} H (most at the thin upper bubble's start), so the extraction itself
carries an uncertainty of a few hundredths of H.

| Quantity (article) | Value | Source |
|---|---|---|
| Fine mesh | {F['nx']} x {F['ny']} = {F['cells']:,} cells, dx = {F['dx']} H, dy = {F['dy']} H | `make_case.py run_f 1200 40` |
| Medium mesh | {M['nx']} x {M['ny']} = {M['cells']:,} cells | `make_case.py run_m 600 20` |
| Fine: iterations, final initial residuals Ux / Uy / p | {F['iters']}, {F['res_ux']:.2e} / {F['res_uy']:.2e} / {F['res_p']:.2e} (started from medium via mapFields) | `run_f/log.simpleFoam` |
| Medium: iterations, residuals | {M['iters']}, {M['res_ux']:.2e} / {M['res_uy']:.2e} / {M['res_p']:.2e} | `run_m/log.simpleFoam` |
| Lower-wall reattachment (fine / medium / Gartling) | {F['low']:.3f} / {M['low']:.3f} / {G['low']} H ({r['err_pct']['low']}% / {r['err_pct_medium']['low']}%) | second-order wall shear |
| Upper-wall separation | {F['up_s']:.3f} / {M['up_s']:.3f} / {G['up_s']} H ({r['err_pct']['up_s']}% / {r['err_pct_medium']['up_s']}%) | same |
| Upper-wall reattachment | {F['up_r']:.3f} / {M['up_r']:.3f} / {G['up_r']} H ({r['err_pct']['up_r']}% / {r['err_pct_medium']['up_r']}%) | same |
| First-cell reading, fine (for comparison) | {fc['low']:.3f} / {fc['up_s']:.3f} / {fc['up_r']:.3f} H | `post.points_first_cell` |
| First-cell reading, medium | {mc['low']:.3f} / {mc['up_s']:.3f} / {mc['up_r']:.3f} H | same |
| Largest difference, fine, article "within 2%", "about 6%" | fine {max(abs(v) for v in r['err_pct'].values())}%, medium {max(abs(v) for v in r['err_pct_medium'].values())}% | |
| Reattachment in step heights | {F['low'] / 0.5:.2f} | low / 0.5 |
| Upper bubble max thickness | {r['up_thick'][1]} H at x = {r['up_thick'][0]} H | cells with u < 0 |
| Fastest backflow (rounded once in the article) | {r['urev_max']:.4f} U at x = {r['urev_x']}, y = {r['urev_y']} H; node grid 0.203 | min of u over fine cells |
| Backflow as share of peak speed | {r['urev_frac_of_peak']} (peak speed {r['umax']} U) | ratio |
| Pressure rise, inlet section (upper half, x = 0) to x = 20 H | {r['p_rise']} rho U^2 | `export.py` (figure text "about 0.20") |
| Lowest pressure | at x = {r['p_min_x']} H, {r['p_min']} rho U^2 relative to x = 20 H | `export.py` |
| Water example (Vancouver plant) | 10 mm inlet slot, 20 mm channel: U = 800 x 1.004e-6 m2/s (20 C) / 0.020 m = 4.02 cm/s | `cfd_part2_article.py` |
| Figure 3 wall shear | nu du/dd, d = distance from the wall: positive = downstream on both walls | `export.py` |
| Browser grid | 401 x 41 nodes, dx 0.05 H, dy 0.025 H, int16 / 20000, {r['size_kb']} KB | `export.py` |

Benchmark values and citation verified Nov 2026: Gartling, D. K. (1990), Int. J. Numer. Methods Fluids 11(7), 953-967,
doi:10.1002/fld.1650110704 (6.10, 4.85, 10.48 as reproduced in the MFIX-Exa backward-facing step tutorial).
Left of x = 0 the browser figure draws the imposed inlet profile, not solved data.
"""
open("RESULTS.md", "w").write(md); print("RESULTS.md written")
