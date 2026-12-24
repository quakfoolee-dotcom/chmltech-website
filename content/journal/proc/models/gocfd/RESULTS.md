# Graphene oxide oxidation: CFD of hot spots, results

Written by summarise.py from the study files. Units: K, °C, W/m²K, mol/s, minutes.

## Calibration against Le et al. 2023 (lumped, pre-registered band)

| Step | Measured rise | Central | Band | Envelope | Within band |
|---|---|---|---|---|---|
| A | 4.9 | 5.62 | ±2.00 | 3.72–13.55 | yes |
| B | 15.3 | 2.48 | ±3.82 | 0.38–6.70 | no |
| C | 61.7 | 79.17 | ±15.42 | 73.16–79.97 | no |

## Flows

| Case | Re | Cells | Steady | Averaged | rms/tip |
|---|---|---|---|---|---|
| lab_100rpm_200cP_laminar_medium | 124 | 16128 | True | False | None |
| lab_100rpm_50cP_laminar_medium | 495 | 16128 | False | True | 0.0 |
| lab_150rpm_200cP_laminar_medium | 186 | 16128 | True | False | None |
| lab_150rpm_50cP_laminar_medium | 743 | 16128 | True | False | None |
| lab_200rpm_10000cP_laminar_medium | 5 | 16128 | True | False | None |
| lab_200rpm_200cP_laminar_coarse | 248 | 5120 | True | False | None |
| lab_200rpm_200cP_laminar_fine | 248 | 51408 | True | False | None |
| lab_200rpm_200cP_laminar_medium | 248 | 16128 | True | False | None |
| lab_200rpm_50cP_laminar_medium | 991 | 16128 | False | True | 0.055 |
| v05_231rpm_2cP_sst_medium | 17161 | 53760 | False | True | 0.055 |
| v1000_18rpm_10000cP_laminar_medium | 54 | 53760 | True | False | None |
| v1000_18rpm_200cP_sst_medium | 2685 | 53760 | False | True | 0.076 |
| v1000_18rpm_2cP_sst_medium | 214798 | 53760 | False | True | 0.06 |
| v1000_18rpm_50cP_sst_medium | 10740 | 53760 | False | True | 0.059 |
| v100_40rpm_200cP_sst_medium | 1246 | 53760 | False | True | 0.083 |
| v100_40rpm_2cP_sst_medium | 99700 | 53760 | False | True | 0.06 |
| v100_40rpm_50cP_sst_coarse | 4985 | 16640 | False | True | 0.094 |
| v100_40rpm_50cP_sst_medium | 4985 | 53760 | False | True | 0.073 |
| v10_86rpm_200cP_laminar_medium | 578 | 53760 | False | True | 0.06 |
| v10_86rpm_2cP_sst_medium | 46277 | 53760 | False | True | 0.067 |
| v10_86rpm_50cP_laminar_medium | 2314 | 53760 | False | True | 0.092 |
| v10_86rpm_50cP_sst_medium | 2314 | 53760 | False | True | 0.084 |

## Lab hot spot after one 1 g addition

| rpm | cP | mesh | tau s | excess peak K | T_max peak °C |
|---|---|---|---|---|---|
| 100 | 50 | medium | 10 | 0.361 | 11.05 |
| 100 | 50 | medium | 60 | 0.071 | 10.84 |
| 100 | 50 | medium | 300 | 0.032 | 10.41 |
| 150 | 50 | medium | 10 | 0.228 | 11.06 |
| 150 | 50 | medium | 60 | 0.057 | 10.81 |
| 150 | 50 | medium | 300 | 0.027 | 10.39 |
| 200 | 50 | medium | 10 | 0.179 | 11.06 |
| 200 | 50 | medium | 60 | 0.034 | 10.77 |
| 200 | 50 | medium | 300 | 0.014 | 10.37 |
| 100 | 200 | medium | 10 | 0.653 | 11.14 |
| 100 | 200 | medium | 60 | 0.133 | 10.81 |
| 100 | 200 | medium | 300 | 0.028 | 10.39 |
| 150 | 200 | medium | 10 | 0.323 | 11.06 |
| 150 | 200 | medium | 60 | 0.061 | 10.79 |
| 150 | 200 | medium | 300 | 0.012 | 10.39 |
| 200 | 200 | medium | 10 | 0.180 | 11.06 |
| 200 | 200 | medium | 60 | 0.033 | 10.78 |
| 200 | 200 | medium | 300 | 0.011 | 10.38 |
| 200 | 200 | coarse | 10 | 0.107 | 11.05 |
| 200 | 200 | coarse | 60 | 0.019 | 10.77 |
| 200 | 200 | fine | 10 | 0.386 | 11.06 |
| 200 | 200 | fine | 60 | 0.076 | 10.80 |
| 200 | 10000 | medium | 10 | 0.932 | 11.75 |
| 200 | 10000 | medium | 60 | 0.240 | 10.90 |

Mean rise per gram: 1.173 K. Full 9 g charge, adiabatic: 10.6 K (feed heat), 20.7 K (solution + reaction); Lakhe measured 16.0 K.

## Mesh study (lab, 200 rpm, 200 cP)

- lab_tau10: excess [0.3860299999999999, 0.17971999999999966, 0.10739000000000054] (fine, medium, coarse) cells [51408, 16128, 5120]: diverging: each refinement changed the value more than the last; no order or GCI can be defined
- lab_tau60: excess [0.07550999999999952, 0.03279000000000032, 0.019320000000000448] (fine, medium, coarse) cells [51408, 16128, 5120]: diverging: each refinement changed the value more than the last; no order or GCI can be defined

## Scale-up: hot-spot excess per feed rate and what-if feed times (not operating limits)

| Vessel | rpm | mesh | cP | model | tau | excess K per g/min | 1x, 10 °C: t_feed min (balance / hot spot) | 3x, 30 °C: t_feed min (balance / hot spot) |
|---|---|---|---|---|---|---|---|---|
| lab | 200 | medium | 200 | laminar | 60 | 0.3403 | any / 0.08 | any / 0.76 |
| lab | 100 | medium | 200 | laminar | 60 | 0.1642 | any / 0.04 | any / 0.42 |
| v10 | 86 | medium | 200 | laminar | 10 | 0.2968 | any / 2.77 | 1.17 / 12.45 |
| v10 | 86 | medium | 200 | laminar | 60 | 0.1492 | any / 1.36 | any / 8.09 |
| v10 | 86 | medium | 50 | sst | 10 | 0.0563 | any / 0.55 | 0.77 / 4.55 |
| v10 | 86 | medium | 50 | sst | 60 | 0.0279 | any / 0.25 | any / 2.48 |
| v100 | 40 | medium | 200 | sst | 10 | 0.0337 | any / 3.27 | 3.77 / 20.25 |
| v100 | 40 | medium | 200 | sst | 60 | 0.0158 | any / 1.51 | 0.00 / 13.42 |
| v100 | 40 | medium | 50 | sst | 10 | 0.0122 | any / 1.20 | 2.75 / 10.68 |
| v100 | 40 | medium | 50 | sst | 60 | 0.0070 | any / 0.67 | 0.00 / 7.61 |
| v1000 | 18 | medium | 200 | sst | 10 | 0.0019 | 0.00 / 1.94 | 10.37 / 26.23 |
| v1000 | 18 | medium | 200 | sst | 60 | 0.0024 | 0.00 / 2.39 | 7.87 / 28.11 |
| v1000 | 18 | medium | 50 | sst | 10 | 0.0016 | 0.00 / 1.56 | 7.55 / 20.05 |
| v1000 | 18 | medium | 50 | sst | 60 | 0.0015 | 0.00 / 1.42 | 4.79 / 18.74 |
| v10 | 86 | medium | 50 | laminar | 10 | 0.2384 | any / 2.22 | 0.77 / 10.00 |
| v100 | 40 | coarse | 50 | sst | 10 | 0.0093 | any / 0.92 | 2.75 / 9.45 |
| v1000 | 18 | medium | 10000 | laminar | 10 | 0.0401 | 0.00 / 37.76 | 22.38 / 168.94 |

## Check of T_max = T_mean + excess

- v10 3.0x: predicted 55.00, CFD 53.72 (error -1.28 K)
- v100 1.0x: predicted 55.00, CFD 24.55 (error -30.45 K)
- v1000 3.0x: predicted 55.00, CFD 55.01 (error +0.01 K)

## Quench

| Vessel | pour min | lumped peak | CFD mean peak | CFD max peak | excess | vol >100 °C |
|---|---|---|---|---|---|---|
| v05 | 1.5 | 118.5 | 118.5 | 157.6 | 12.07 | 1.00e+00 |
| v10 | 2 | 80.8 | 82.5 | 134.5 | 28.39 | 2.39e-01 |
| v10 | 10 | 48.1 | 16.5 | 52.3 | 34.38 | 0.00e+00 |
| v100 | 5 | 79.5 | 29.0 | 121.1 | 91.63 | 1.62e-03 |
| v100 | 15 | 58.7 | 13.1 | 61.3 | 45.05 | 0.00e+00 |
| v100 | 30 | 40.7 | 9.1 | 36.1 | 24.81 | 0.00e+00 |
| v1000 | 10 | 81.1 | 18.9 | 120.4 | 98.77 | 1.52e-03 |
| v1000 | 30 | 62.0 | 9.6 | 60.6 | 46.95 | 0.00e+00 |
| v1000 | 60 | 44.2 | 7.3 | 35.6 | 25.66 | 0.00e+00 |

- v10: what-if shortest pour 7.7 min
- v100: what-if shortest pour 16.8 min
- v1000: what-if shortest pour 36.2 min
