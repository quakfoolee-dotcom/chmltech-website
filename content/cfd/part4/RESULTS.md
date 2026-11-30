# CFD series Part 4: where every number comes from

All numbers are computed by `content/cfd/part4/export.py` from the OpenFOAM v1912 runs in `content/cfd/part4/runs/<OpenFOAM model>_<mesh>/`
(case files written by `make_case.py`, run by `run_all.sh` / `run_extra.sh`, logs `log.simpleFoam`) and stored in `results.json`.
The article (`content/articles/cfd_part4_article.py`) and the figure data (`assets/data/cfd/part4/`) read only that file.

Reattachment length: zero crossing (negative to positive, downstream-most) of the wall shear stress on `lowerWall`,
computed as (nu + nut_wall) * Ux_cell / wall distance, linear interpolation between faces (`post.py`). y+ uses the same shear stress.

## Measured value

- x_r/H = 6.26 +/- 0.1: Driver and Seegmiller (1985), AIAA Journal 23(2), 163-171; also NASA Turbulence Modeling Resource, 2D backward facing step validation case.
- Reference conditions: U_ref = 44.2 m/s, Re_H about 36,000, boundary layer about 1.5 H at x = -4 H, H = 12.7 mm (NASA TMR; NPARC archive; OpenFOAM v2212 docs).

## Six models, medium mesh (Table 3, Figure 2)

| Model | Case | Cells | x_r/H | vs measured | mean nut/nu 0<x<3H, 0.5<y<1.5H | peak nut/nu | delta99 at -4H (H) | U_ref m/s | Re_H | y+ up (mean) | iterations | CPU s | final initial residuals | x_r history |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard k–ε | runs/kEpsilon_medium | 43140 | 5.3907 | -13.89% | 129.0 | 540.0 | 1.707 | 44.274 | 36061 | 21.1 | 2000 | 143 | Ux 3.6e-06, Uy 5.7e-06, p 3.3e-05, epsilon 1.1e-06, k 1.9e-06 | 500: 5.3891, 1000: 5.3909, 1500: 5.3907, 2000: 5.3907 |
| RNG k–ε | runs/RNGkEpsilon_medium | 43140 | 6.2402 | -0.32% | 93.0 | 442.0 | 1.634 | 44.194 | 35995 | 20.6 | 2000 | 141 | Ux 1.2e-06, Uy 3.0e-06, p 1.8e-05, epsilon 8.6e-07, k 1.3e-06 | 500: 6.2223, 1000: 6.2403, 1500: 6.2402, 2000: 6.2402 |
| Realizable k–ε | runs/realizableKE_medium | 43140 | 6.3938 | 2.14% | 82.0 | 455.0 | 1.541 | 44.143 | 35953 | 20.4 | 2000 | 149 | Ux 4.9e-06, Uy 1.2e-05, p 3.3e-05, epsilon 1.6e-06, k 2.9e-15 | 500: 8.7447, 1000: 6.3928, 1500: 6.3937, 2000: 6.3938 |
| Wilcox k–ω | runs/kOmega_medium | 43140 | 5.8204 | -7.02% | 138.0 | 489.0 | 1.858 | 44.277 | 36062 | 21.2 | 2000 | 121 | Ux 5.0e-06, Uy 3.1e-06, p 6.8e-05, omega 1.3e-05, k 2.2e-06 | 500: 5.8211, 1000: 5.8206, 1500: 5.8204, 2000: 5.8204 |
| k–ω SST | runs/kOmegaSST_medium | 43140 | 6.1878 | -1.15% | 118.0 | 413.0 | 1.511 | 44.206 | 36005 | 20.6 | 2000 | 146 | Ux 1.1e-05, Uy 2.0e-05, p 1.9e-04, omega 1.7e-04, k 4.8e-06 | 500: 6.188, 1000: 6.1878, 1500: 6.1877, 2000: 6.1878 |
| Spalart–Allmaras | runs/SpalartAllmaras_medium | 43140 | 5.7117 | -8.76% | 179.0 | 440.0 | 1.692 | 44.255 | 36045 | 21.0 | 2000 | 115 | Ux 1.3e-07, Uy 2.0e-07, p 2.5e-06, nuTilda 3.4e-06 | 500: 5.726, 1000: 5.7119, 1500: 5.7117, 2000: 5.7117 |

## Finding B1 (red team): frozen k equation in the first realizable k-epsilon runs

- `runs/realizableKE_medium_frozenk_uniformstart`: 1976 k solves with 'No Iterations 0'; `runs/realizableKE_medium_frozenk_restart` (restart from the k-epsilon field): 2882. The restart gave x_r = 6.0656 H, quoted in the first draft and withdrawn.
- Fix: `minIter 1` for every solved field in `make_case.py`; all six medium runs were rerun from a uniform start with it. The five other models give the same x_r as before to 4 decimals; realizable k-epsilon now gives the value in the table above. `export.py` stops if any turbulence equation does 0 iterations in the last 100 iterations of any run; the medium, coarse, fine and resolved runs all pass (counts per run below).

## Bounding

Iterations in which OpenFOAM clipped negative k, epsilon, omega or nuTilda ('bounding' in the log): Standard k–ε 1979, RNG k–ε 1967, Realizable k–ε 1995, Wilcox k–ω 353, k–ω SST 1168, Spalart–Allmaras 1; mesh study kOmegaSST coarse 660, kOmegaSST medium 1168, kOmegaSST fine 1258, kOmegaSST resolved 6, kEpsilon coarse 7, kEpsilon medium 1979, kEpsilon fine 2000, SpalartAllmaras coarse 0, SpalartAllmaras medium 1, SpalartAllmaras fine 3, SpalartAllmaras resolved 0.

## Times

Run times are CPU time (the last ExecutionTime in each log, summed over log parts), one core. Spalart-Allmaras resolved ran in two parts that overlap by 540 iterations (part 1 to 4,290, part 2 from the 3,750 write); its CPU time counts both.

## Mesh and wall-treatment study (Table 4, Figure 3)

| Model | Mesh | Cells | y+ up (mean) | x_r/H | drift over last 3 quarters (H) | iterations | CPU s | relaxation U/turb | zero-iteration solves | field results |
|---|---|---|---|---|---|---|---|---|---|---|
| kOmegaSST | coarse | 21644 | 20.6 | 6.1787 | 0.0001 | 2000 | 64 | 0.9/0.7 | 0 | from results_before_redteam.json (time folders deleted) |
| kOmegaSST | medium | 43140 | 20.6 | 6.1878 | 0.0001 | 2000 | 146 | 0.9/0.7 | 0 | solved now |
| kOmegaSST | fine | 86590 | 20.6 | 6.1907 | 0.0002 | 2000 | 338 | 0.9/0.7 | 0 | from results_before_redteam.json (time folders deleted) |
| kOmegaSST | resolved | 73000 | 0.5 | 6.4517 | 0.0324 | 5000 | 749 | 0.9/0.7 | 0 | from results_before_redteam.json (time folders deleted) |
| kEpsilon | coarse | 21644 | 21.1 | 5.3917 | 0.0001 | 1894 | 62 | 0.7/0.5 | 0 | from results_before_redteam.json (time folders deleted) |
| kEpsilon | medium | 43140 | 21.1 | 5.3907 | 0.0002 | 2000 | 143 | 0.9/0.7 | 0 | solved now |
| kEpsilon | fine | 86590 | 21.1 | 5.3912 | 0.0091 | 2000 | 340 | 0.9/0.7 | 0 | from results_before_redteam.json (time folders deleted) |
| SpalartAllmaras | coarse | 21644 | 21.0 | 5.7119 | 0.0001 | 2000 | 51 | 0.9/0.7 | 0 | from results_before_redteam.json (time folders deleted) |
| SpalartAllmaras | medium | 43140 | 21.0 | 5.7117 | 0.0002 | 2000 | 115 | 0.9/0.7 | 0 | solved now |
| SpalartAllmaras | fine | 86590 | 21.0 | 5.7158 | 0.0105 | 2000 | 305 | 0.9/0.7 | 0 | from results_before_redteam.json (time folders deleted) |
| SpalartAllmaras | resolved | 73000 | 0.5 | 6.0283 | 0.0203 | 5000 | 751 | 0.7/0.5 | 0 | from results_before_redteam.json (time folders deleted) |

- Spread between models (medium mesh): 5.3907 to 6.3938 H = 16.0% of the measured value.
- Largest change medium -> fine among the three models: 0.07%.
- Wall-function meshes keep the first-cell height (0.03 H) the same on every level; only the cell counts change (`make_case.py`, LEVELS).
- Wall-resolved mesh: first cell 0.0008 H. Spalart-Allmaras on it diverged from a uniform start at relaxation 0.9/0.7 and at 0.5/0.5 (`runs/SpalartAllmaras_resolved_relax09_diverged`, `_relax05_diverged`: nuTilda collapsed, then the pressure solver blew up).
  The quoted run starts from the medium-mesh Spalart-Allmaras solution interpolated with mapFields, relaxation 0.7/0.5, 5,000 iterations (run in two parts: `log.simpleFoam.part1` to iteration 4,290, then from the 3,750 write to 5,000).
- Coarse standard k-epsilon diverged at relaxation 0.9/0.7 and was rerun at 0.7/0.5 (disclosed under Table 4); it met the residual targets at 1894 iterations.

## Reproducing

- The solved time folders and meshes were deleted to keep the repository small (logs kept, gzipped). The coarse, fine and resolved field results (x_r, y+, boundary layer) are carried from the first export (`results_before_redteam.json`); their log results (iterations, residuals, CPU time, zero-iteration and bounding checks) are recomputed from the logs on every export. The medium-mesh time folders were also deleted after the final export, so `export.py` needs the six medium runs repeated first (`NITER=2000 ./run_all.sh "realizableKE:medium kOmegaSST:medium kEpsilon:medium RNGkEpsilon:medium kOmega:medium SpalartAllmaras:medium"`, about 2.5 min CPU each); the coarse, fine and resolved runs need `./run_all.sh` / `./run_extra.sh` only to regenerate their fields. The first-draft medium logs are kept in `runs/old_medium/`.
- OpenFOAM v1912 as packaged for Ubuntu here crashes in function objects (wallShearStress, yPlus: 'sha1' IOstream error), so `post.py` and `foamread.py` read the ASCII fields directly.

## Not computed here

- Model descriptions (Table 1) and the process-equipment guidance (Table 5) summarize the cited model papers and common practice; they are not results of these runs.
- DNS cost scaling with Re^3: Pope (2000).
