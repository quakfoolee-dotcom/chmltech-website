# CFD series Part 5: where every number comes from

Article: `content/articles/cfd_part5_article.py` → `content/articles/can-you-trust-cfd-checking-it-against-hand-calculations.json`. All numbers are read from `content/cfd/part5/results.json`, written by `post.py` from the OpenFOAM v1912 runs (`cases.py`, `bend.py`). Browser data: `assets/data/cfd/part5/straight.json`, `bend.json` (same script). Rebuild:

```
python3 content/cfd/part5/cases.py straight   # 16 straight-pipe runs, about 3 minutes
python3 content/cfd/part5/cases.py bend       # 108,000 cells, about 5 minutes
python3 -I content/cfd/part5/post.py
python3 content/articles/cfd_part5_article.py
python3 content/cfd/part5/preview.py && python3 content/cfd/part5/shoot.py
```

The large solver outputs (time directories, VTK, meshes) are deleted after `post.py`; rerun the cases to regenerate them. Case setups and solver logs (log.simpleFoam gzipped; post.py reads the plain file, so gunzip after a rerun is not needed: a rerun writes it fresh) are kept in `run/`.

Note: OpenFOAM function objects (yPlus, wallShearStress, sampling) fail in this Ubuntu package build of v1912 with an `IOstream "sha1"` error, so y+, wall shear, section averages and fluxes are computed in `post.py` from `foamToVTK` output, the force balance and the solver's `phi` field.

## Inputs (from the equipment sizing series, imported, not retyped)

| Quantity | Value | Source |
|---|---|---|
| Bore, 1½ in. sch 40 | 40.94 mm | `sizing_line_article.R15['id']` |
| Density / viscosity | 850 kg/m³ / 0.60 mPa·s | `sizing_articles.RHO, MU` |
| Rated flow | 8.088 m³/h | `sizing_line_article.Q_R` |
| Mean speed | 1.7067 m/s | Q / area |
| Roughness | 0.045 mm | as Part 5 of the sizing series; used as Ks in the CFD |
| Laminar check oil | 60 mPa·s | chosen (Re ≈ 1,000), inside the viscosity what-if of the sizing Part 5 figure |

## Hand calculations (`post.py`)

| Quantity | Value |
|---|---|
| Re at rated flow | 98988 |
| Colebrook f (0.045 mm) / loss | 0.02252 / 68.11 kPa per 100 m |
| Swamee–Jain f / loss (= sizing Part 5) | 0.02270 / 68.65 kPa per 100 m |
| Colebrook smooth f / loss | 0.01803 / 54.52 kPa per 100 m |
| Hagen–Poiseuille, 60 mPa·s | 195.51 kPa per 100 m |

## Straight pipe, k-epsilon, rough wall (Ks 0.045 mm), 18 radial cells, cyclic 5° wedge (±2.5°), meanVelocityForce

| Flow | Re | CFD kPa/100 m | Colebrook | Diff | y+ | ks+ | iterations | final residuals U, k, ε |
|---|---|---|---|---|---|---|---|---|
| 50% | 49494 | 15.345 | 18.387 | -16.55% | 34.6 | 2.74 | 4000 | 8.1e-15, 1.1e-15, 1.4e-16 |
| 75% | 74241 | 32.638 | 39.414 | -17.19% | 50.5 | 4.00 | 4000 | 7.8e-15, 1.4e-15, 2.0e-16 |
| 100% | 98988 | 56.701 | 68.110 | -16.75% | 66.6 | 5.27 | 4000 | 1.7e-14, 1.3e-15, 1.4e-16 |
| 125% | 123735 | 87.829 | 104.443 | -15.91% | 82.8 | 6.56 | 4000 | 1.3e-14, 1.1e-15, 1.2e-16 |

CFD f at rated flow 0.01875; τw 5.803 Pa; uτ 0.0826 m/s; Colebrook matches CFD at Ks = 0.0058 mm. Pressure residual stays ~0.06 (see article Check 4). Monitor steady to 1%/0.1%/0.01% from iterations {'0.01': 100, '0.001': 157, '0.0001': 187}.

## Mesh study (k-epsilon, rated flow)

| Radial cells | y+ | kPa/100 m |
|---|---|---|
| 12 | 99.9 | 56.717 |
| 18 | 66.6 | 56.701 |
| 27 | 44.3 | 56.626 |

Spread 0.159% of the 18-cell value.

## Smooth wall

- k-epsilon, wall function, 18 cells: 52.763 kPa/100 m, f 0.01745, -3.21% vs smooth Colebrook, y+ 64.2

| SST (kOmegaSST, nutLowReWallFunction) | radial cells | y+ | kPa/100 m | vs smooth Colebrook | monitor spread, last 800 its |
|---|---|---|---|---|---|
| sst_coarse | 40 | 4.63 | 56.370 | +3.40% | 0.0000% |
| sst_y1 | 80 | 1.12 | 50.947 | -6.55% | 0.0000% |
| sst_smooth | 100 | 0.26 | 54.141 | -0.69% | 0.0000% |
| sst_fine | 120 | 0.17 | 54.683 | +0.31% | 0.0000% |
| sst_y008 | 160 | 0.08 | 55.289 | +1.42% | 0.0000% |
| sst_y004 | 200 | 0.04 | 55.579 | +1.95% | 0.0015% |

Article: below y+ 0.3 the SST result is within about 2% (−0.7% to +2.0%) and still drifts with the wall cell; near y+ 1 it is 6.5% low (OpenFOAM omegaWallFunction).

## Roughness constant

- k-epsilon rough wall with Cs = 1.0 (`turb_cs1`): 60.116 kPa/100 m, -11.74% vs Colebrook (Cs 0.5: −16.75%).
- Split of the 16.8% gap: smooth-wall k-epsilon is -3.21% (model, about 3 points); 1 − 0.8325/0.9679 = 14.0% from the roughness functions. Rough/smooth friction in the CFD +7.5%; in Colebrook +24.9%.

## Laminar, 60 mPa·s, 30 radial cells

Re 989.9; CFD 195.775 kPa/100 m vs exact 195.511 (+0.135%); fastest cell / mean 1.9969.

## Conservation

- Energy at rated flow: Q·ΔP = 127.4 W per 100 m; ΔT = ΔP/(ρ cp) = 0.0334 K per 100 m (cp 2.0 kJ/kg·K from the sizing series).
- Straight cases: the mean speed is imposed by meanVelocityForce (not a check; the figure labels it "Mean speed (set)"); bulk velocity from the cells vs set value, error 1.1e-05%.
- Bend: inlet 8.0550 m³/h, outlet 8.0550 m³/h (sum of phi on each patch), imbalance -3.4e-07%. Inlet flow is 0.41% below rated because the 40-sided polygon cross-section has 0.41% less area than the circle; the inlet is set at the design mean speed.

## Solver check: zero-iteration solves (post.py `solve_check`, runs on every rebuild)

OpenFOAM v1912 skips a field ("No Iterations 0") once its residual is below the solver tolerance. All cases now run with `minIter 1` on every field, so no field is skipped. Before that change, the k-epsilon and SST runs skipped U, k, ε or ω only after their residuals reached the 1e-12 tolerance, and after the monitor had settled, except `sst_y004`, where ω was first skipped at step 5,693 against a monitor settled at 5,954 (it then moved 0.03%). After the rerun with `minIter 1` every result moved by 0.002% or less; the only visible change is the y+ 0.04 SST row (+1.95% now rounds to +2.0%). post.py stops the build if any field is skipped before the monitor settles to 0.01% or while its residual is above 1e-10.

| Case | steps | zero-iteration steps (all fields) | frozen |
|---|---|---|---|
| bend_15 | 417 | 0 | none |
| lam_60 | 3000 | 0 | none |
| mesh_12 | 4000 | 0 | none |
| mesh_27 | 4000 | 0 | none |
| smooth_ke | 4000 | 0 | none |
| sst_coarse | 8000 | 0 | none |
| sst_fine | 8000 | 0 | none |
| sst_smooth | 8000 | 0 | none |
| sst_y004 | 8000 | 0 | none |
| sst_y008 | 8000 | 0 | none |
| sst_y1 | 8000 | 0 | none |
| turb_100 | 4000 | 0 | none |
| turb_125 | 4000 | 0 | none |
| turb_50 | 4000 | 0 | none |
| turb_75 | 4000 | 0 | none |
| turb_cs1 | 4000 | 0 | none |

## Bend (108,000 cells; O-grid 10×10 core + 4×(10 radial × 10); axial 60 + 36 + 120; r/D 1.5; 40 D straight before, 80 D after; uniform inlet)

Rerun after the red team (M1): the first run had 40 D downstream and its fit window (20–35 D) was inside the recovery zone.

| Quantity | Value |
|---|---|
| Iterations to residual targets (p 1e-6, U/k/ε 1e-7) | 417 |
| Run time | 155 s |
| Pressure change at 20 D upstream, iteration 250 → 417 | 0.00008% |
| f upstream (fit −30 D to −8 D) vs cyclic | 0.01848 vs 0.01875 (-1.43%) |
| Downstream local gradient / developed (cyclic), 4 D windows from the bend exit | 0: 0.564, 4: 1.319, 8: 1.245, 12: 1.145, 16: 1.094, 20: 1.061, 24: 1.039, 28: 1.026, 32: 1.019, 36: 1.011, 40: 1.004, 44: 0.998, 48: 0.995, 52: 0.994, 56: 0.995, 60: 0.997, 64: 0.999, 68: 1.000, 72: 1.001, 76: 1.002 |
| Gradient back within 1% of developed from | 40 D |
| K, free line fits (up −30…−8 D, down 55…78 D) | 0.2609 |
| K, downstream line with the developed slope | 0.2595 |
| K, both lines with the developed slope | 0.2544 |
| K with a 20–35 D downstream window (inside recovery) | 0.2369 |
| K excess (bend-length friction removed) | 0.2173 |
| Ito (1960) via Blevins (1984) | 0.2274 (+14.75%) |
| Rennels & Hudson (2012) with Colebrook f | 0.2643 (-1.29%) |
| Crane TP-410: 14 fT, fT 0.021 | 0.2940 (-11.27%) |
| Sizing Part 5: L/D 30 × f | 0.6810 |
| First-cell y+ (outer-block mid-line, from upstream f) | 59.5 |
| Inlet / outlet flow (sum of phi) | 8.0550 / 8.0550 m³/h (-3.4e-07%) |
| ρv²/2 | 1.238 kPa |
| Long-radius elbow on this bore (ASME B16.9 radius 1.5 × NPS = 57.15 mm) | r/D = 1.40 |

Section averages in the bend are area-weighted (cell volume × Rb / local radius). Correlation formulas follow the `fluids` package's implementations of the same sources, checked by hand and by the red team.

## Sources checked on the web (November 2026)

- Langelandsvik, Kunkel & Smits (2008), J. Fluid Mech. 595, 323–339: transition much more abrupt than Colebrook; ks = 1.6 × rms.
- Crane TP-410 bend table (r/D 1.5 → 14 fT), Rennels & Hudson bend formula, Ito (1960) via Blevins: as implemented and cited in `fluids.fittings`.
- OpenFOAM `nutkRoughWallFunction`: Cebeci–Bradshaw fit to Nikuradse, Cs default 0.5 (red team, openfoam.com API).

## Known weaknesses (all stated in the article)

- The rough-wall comparison mixes two roughness models; neither is measured for this pipe. Cs changes the CFD answer (−16.8% at 0.5, −11.7% at 1.0). The article keeps the design value.
- The bend is one mesh, k-epsilon with wall functions (y+ ≈ 60) and the rough-wall function, against Ito's smooth bends: a consistency check, not full validation.
- The SST result drifts slowly with y+ below 0.3 (within about 2%).
- In the figure, bend streaks move parallel to the wall at the solved speed; the secondary flow is drawn only in the two sections. Between solved flows the straight-pipe values are interpolated.
