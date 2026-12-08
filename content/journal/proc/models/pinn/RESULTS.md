# Results — PINN against a conventional solver

Machine: Intel(R) Xeon(R) Processor @ 2.10GHz, one thread per run, no GPU. Software: torch 2.15.0+cpu, numpy 2.5.3, scipy 1.18.1, openfoam v1912.

## 1. Boundary layer, c' = c''/Pe (maximum error at 2,001 points; CPU s)

| Pe | PINN max error, 3 seeds (min / median / max) | PINN CPU s (median) | FD central nodes to match | FD CPU s | ratio |
|---|---|---|---|---|---|
| 1 | 1.16e-06 / 1.90e-06 / 2.67e-06 | 20.4 | 641 | 3.69e-04 | 55339 |
| 10 | 4.98e-06 / 3.86e-05 / 7.33e-05 | 21.2 | 641 | 3.33e-04 | 63592 |
| 50 | 9.91e-06 / 3.46e-05 / 4.65e-05 | 20.4 | 5121 | 1.54e-03 | 13220 |
| 200 | 5.92e-01 / 5.92e-01 / 5.92e-01 | 21.1 | 41 | 1.73e-04 | 122168 |
| 200_n2001 | 4.76e-05 / 1.80e-02 / 5.91e-01 | 83.0 | 641 | 3.23e-04 | 257186 |

Pe = 200 with 201 points: every seed failed; `200_n2001` is the same with 2,001 points. The FD match at Pe = 200 is against a failed PINN and means nothing.

### Finite differences (max error, interpolated / at nodes; CPU s)

| Pe | scheme | nodes | max error | node max error | CPU s |
|---|---|---|---|---|---|
| 1 | central | 11 | 1.86e-03 | 1.01e-04 | 1.77e-04 |
| 1 | central | 21 | 4.79e-04 | 2.51e-05 | 1.83e-04 |
| 1 | central | 41 | 1.22e-04 | 6.29e-06 | 1.80e-04 |
| 1 | central | 81 | 3.06e-05 | 1.57e-06 | 2.01e-04 |
| 1 | central | 161 | 7.68e-06 | 3.93e-07 | 2.13e-04 |
| 1 | central | 321 | 1.92e-06 | 9.83e-08 | 2.60e-04 |
| 1 | central | 641 | 4.79e-07 | 2.46e-08 | 3.69e-04 |
| 1 | central | 1281 | 1.20e-07 | 6.15e-09 | 6.10e-04 |
| 1 | central | 2561 | 3.00e-08 | 1.54e-09 | 8.60e-04 |
| 1 | central | 5121 | 7.49e-09 | 3.83e-10 | 1.56e-03 |
| 1 | upwind | 11 | 6.88e-03 | 5.67e-03 | 1.68e-04 |
| 1 | upwind | 21 | 3.24e-03 | 2.92e-03 | 1.70e-04 |
| 1 | upwind | 41 | 1.57e-03 | 1.49e-03 | 1.90e-04 |
| 1 | upwind | 81 | 7.69e-04 | 7.49e-04 | 2.35e-04 |
| 1 | upwind | 161 | 3.81e-04 | 3.76e-04 | 2.83e-04 |
| 1 | upwind | 321 | 1.90e-04 | 1.88e-04 | 2.51e-04 |
| 1 | upwind | 641 | 9.46e-05 | 9.43e-05 | 3.10e-04 |
| 1 | upwind | 1281 | 4.72e-05 | 4.72e-05 | 4.86e-04 |
| 1 | upwind | 2561 | 2.36e-05 | 2.36e-05 | 1.02e-03 |
| 1 | upwind | 5121 | 1.18e-05 | 1.18e-05 | 1.57e-03 |
| 10 | central | 11 | 6.30e-02 | 3.45e-02 | 1.64e-04 |
| 10 | central | 21 | 2.15e-02 | 7.87e-03 | 1.68e-04 |
| 10 | central | 41 | 6.41e-03 | 1.93e-03 | 1.71e-04 |
| 10 | central | 81 | 1.76e-03 | 4.79e-04 | 1.86e-04 |
| 10 | central | 161 | 4.64e-04 | 1.20e-04 | 2.11e-04 |
| 10 | central | 321 | 1.19e-04 | 2.99e-05 | 2.49e-04 |
| 10 | central | 641 | 2.81e-05 | 7.48e-06 | 3.33e-04 |
| 10 | central | 1281 | 7.27e-06 | 1.87e-06 | 5.24e-04 |
| 10 | central | 2561 | 1.85e-06 | 4.67e-07 | 8.91e-04 |
| 10 | central | 5121 | 4.66e-07 | 1.17e-07 | 1.51e-03 |
| 10 | upwind | 11 | 1.53e-01 | 1.32e-01 | 1.63e-04 |
| 10 | upwind | 21 | 8.39e-02 | 7.64e-02 | 1.62e-04 |
| 10 | upwind | 41 | 4.40e-02 | 4.17e-02 | 1.86e-04 |
| 10 | upwind | 81 | 2.25e-02 | 2.18e-02 | 1.87e-04 |
| 10 | upwind | 161 | 1.14e-02 | 1.12e-02 | 2.05e-04 |
| 10 | upwind | 321 | 5.71e-03 | 5.67e-03 | 2.45e-04 |
| 10 | upwind | 641 | 2.86e-03 | 2.85e-03 | 3.17e-04 |
| 10 | upwind | 1281 | 1.43e-03 | 1.43e-03 | 4.87e-04 |
| 10 | upwind | 2561 | 7.17e-04 | 7.17e-04 | 7.90e-04 |
| 10 | upwind | 5121 | 3.59e-04 | 3.59e-04 | 1.46e-03 |
| 50 | central | 11 | 4.36e-01 | 4.36e-01 | 1.58e-04 |
| 50 | central | 21 | 1.95e-01 | 1.93e-01 | 1.64e-04 |
| 50 | central | 41 | 8.58e-02 | 5.57e-02 | 1.71e-04 |
| 50 | central | 81 | 3.09e-02 | 1.21e-02 | 1.87e-04 |
| 50 | central | 161 | 9.56e-03 | 3.02e-03 | 2.09e-04 |
| 50 | central | 321 | 2.69e-03 | 7.49e-04 | 2.57e-04 |
| 50 | central | 641 | 6.50e-04 | 1.87e-04 | 3.37e-04 |
| 50 | central | 1281 | 1.69e-04 | 4.68e-05 | 5.08e-04 |
| 50 | central | 2561 | 4.32e-05 | 1.17e-05 | 8.34e-04 |
| 50 | central | 5121 | 1.13e-05 | 2.92e-06 | 1.54e-03 |
| 50 | upwind | 11 | 5.35e-01 | 1.60e-01 | 1.62e-04 |
| 50 | upwind | 21 | 3.56e-01 | 2.04e-01 | 1.67e-04 |
| 50 | upwind | 41 | 1.95e-01 | 1.58e-01 | 1.76e-04 |
| 50 | upwind | 81 | 1.06e-01 | 9.22e-02 | 1.82e-04 |
| 50 | upwind | 161 | 5.47e-02 | 5.07e-02 | 2.04e-04 |
| 50 | upwind | 321 | 2.80e-02 | 2.70e-02 | 2.56e-04 |
| 50 | upwind | 641 | 1.42e-02 | 1.39e-02 | 3.36e-04 |
| 50 | upwind | 1281 | 7.14e-03 | 7.07e-03 | 4.88e-04 |
| 50 | upwind | 2561 | 3.58e-03 | 3.56e-03 | 9.10e-04 |
| 50 | upwind | 5121 | 1.79e-03 | 1.79e-03 | 1.50e-03 |
| 200 | central | 11 | 1.10e+00 | 1.10e+00 | 1.61e-04 |
| 200 | central | 21 | 6.67e-01 | 6.67e-01 | 1.70e-04 |
| 200 | central | 41 | 4.35e-01 | 4.35e-01 | 1.73e-04 |
| 200 | central | 81 | 1.95e-01 | 1.93e-01 | 1.88e-04 |
| 200 | central | 161 | 8.58e-02 | 5.57e-02 | 2.03e-04 |
| 200 | central | 321 | 3.06e-02 | 1.21e-02 | 2.42e-04 |
| 200 | central | 641 | 8.68e-03 | 3.02e-03 | 3.23e-04 |
| 200 | central | 1281 | 2.41e-03 | 7.49e-04 | 4.86e-04 |
| 200 | central | 2561 | 5.35e-04 | 1.87e-04 | 8.70e-04 |
| 200 | central | 5121 | 1.59e-04 | 4.68e-05 | 1.55e-03 |
| 200 | upwind | 11 | 8.07e-01 | 4.76e-02 | 1.67e-04 |
| 200 | upwind | 21 | 6.91e-01 | 9.09e-02 | 1.70e-04 |
| 200 | upwind | 41 | 5.35e-01 | 1.60e-01 | 1.83e-04 |
| 200 | upwind | 81 | 3.56e-01 | 2.04e-01 | 1.94e-04 |
| 200 | upwind | 161 | 1.95e-01 | 1.58e-01 | 2.15e-04 |
| 200 | upwind | 321 | 1.05e-01 | 9.22e-02 | 2.60e-04 |
| 200 | upwind | 641 | 5.47e-02 | 5.07e-02 | 3.32e-04 |
| 200 | upwind | 1281 | 2.80e-02 | 2.70e-02 | 4.88e-04 |
| 200 | upwind | 2561 | 1.41e-02 | 1.39e-02 | 8.08e-04 |
| 200 | upwind | 5121 | 7.14e-03 | 7.07e-03 | 1.42e-03 |

## 2. Hyperparameters at Pe = 50 (max error per seed; CPU s median)

| configuration | seed 0 | seed 1 | seed 2 | CPU s |
|---|---|---|---|---|
| baseline | 9.91e-06 | 3.46e-05 | 4.65e-05 | 20.4 |
| n51 | 3.09e-05 | 6.20e-03 | 2.56e-05 | 14.6 |
| n801 | 1.06e-04 | 2.16e-05 | 1.07e-04 | 39.9 |
| w16 | 3.31e-05 | 8.06e-05 | 5.09e-05 | 14.6 |
| w64 | 4.84e-05 | 4.00e-05 | 4.71e-05 | 31.5 |
| lr1e-2 | 1.89e-05 | 4.41e-05 | 1.21e-04 | 20.2 |
| lr1e-4 | 1.02e-05 | 2.44e-05 | 6.27e-05 | 19.5 |
| adamonly | 3.05e-03 | 6.92e-03 | 4.03e-04 | 47.1 |

Spread over 24 runs: 9.91e-06 to 6.92e-03 (factor 698).

## 3. Inverse, 1D (true Pe = 8)

| draw | least squares Pe (±SE) | PINN Pe, seeds 0/1/2 | PINN CPU s |
|---|---|---|---|
| 0 | 8.122 ± 0.129 | 8.087 / 8.087 / 8.087 | 18.4 |
| 1 | 7.876 ± 0.129 | 7.899 / 7.899 / 7.899 | 20.3 |
| 2 | 8.219 ± 0.131 | 8.162 / 8.162 / 8.163 | 20.5 |

## 4. Lid-driven cavity, Re = 100

| OpenFOAM mesh | iterations | CPU s | Ghia RMS | u min | error vs 128² |
|---|---|---|---|---|---|
| 32 × 32 | 211 | 0.24 | 0.0015 | -0.2106 | 6.141% |
| 64 × 64 | 660 | 2.78 | 0.0019 | -0.2132 | 2.319% |
| 128 × 128 | 2288 | 40.2 | 0.0024 | -0.2138 | 0.000% |

PINN, wall weight 1:

| seed | error vs OpenFOAM 128² | near walls | interior | Ghia RMS | u min | CPU s | final PDE | final wall |
|---|---|---|---|---|---|---|---|---|
| 0 | 15.96% | 11.04% | 21.21% | 0.0263 | -0.1644 | 1401 | 1.04e-04 | 2.62e-04 |
| 1 | 14.16% | 9.88% | 18.75% | 0.0242 | -0.1732 | 1409 | 1.02e-04 | 2.67e-04 |
| 2 | 11.16% | 8.82% | 13.90% | 0.0177 | -0.1831 | 1420 | 5.45e-05 | 1.14e-04 |

PINN, wall weight 10:

| seed | error vs OpenFOAM 128² | near walls | interior | Ghia RMS | u min | CPU s | final PDE | final wall |
|---|---|---|---|---|---|---|---|---|
| 0 | 8.60% | 5.63% | 11.66% | 0.0166 | -0.2003 | 1423 | 2.07e-04 | 1.55e-05 |
| 1 | 15.20% | 9.58% | 20.87% | 0.0266 | -0.1793 | 1411 | 4.74e-04 | 4.93e-05 |
| 2 | 9.31% | 7.04% | 11.89% | 0.0165 | -0.1934 | 1409 | 2.70e-04 | 1.04e-05 |

PINN, wall weight 1, L-BFGS cap 10,000 evaluations (long run):

| seed | error vs OpenFOAM 128² | near walls | interior | Ghia RMS | u min | CPU s | final PDE | final wall |
|---|---|---|---|---|---|---|---|---|
| 0 | 11.99% | 9.36% | 15.04% | 0.0192 | -0.1772 | 1603 | 5.74e-05 | 1.27e-04 |

## 5. Inverse, cavity (true Re = 100)

OpenFOAM search on 64 × 64: Re = 97.66 (-2.34%), 9 solves, 25.9 CPU s.
- PINN seed 0 (L-BFGS cap 2,000 evaluations): Re = 124.43 (+24.43%), 1434 CPU s, field error vs OpenFOAM 128² 5.73%
- PINN seed 1 (L-BFGS cap 2,000 evaluations): Re = 127.97 (+27.97%), 1422 CPU s, field error vs OpenFOAM 128² 7.53%
- PINN seed 2 (L-BFGS cap 2,000 evaluations): Re = 139.17 (+39.17%), 1414 CPU s, field error vs OpenFOAM 128² 7.23%
- PINN seed 0 (cap 10,000, stopped at 7280): Re = 106.40 (+6.40%), 1659 CPU s, field error 4.08%, u min -0.2114
- PINN seed 1 (cap 10,000, stopped at 8109): Re = 111.00 (+11.00%), 2046 CPU s, field error 4.45%, u min -0.2112
- PINN seed 2 (cap 10,000, stopped at 10221): Re = 103.37 (+3.37%), 2197 CPU s, field error 3.41%, u min -0.2110
- OpenFOAM search check nf64: Re = 100.09 (+0.09%), 10 solves, 29.5 CPU s
- OpenFOAM search check n128: Re = 97.59 (-2.41%), 9 solves, 430.1 CPU s

## 6. Extra checks

OpenFOAM 128² own error (Richardson, field norm): 3.58% (order 0.72); away from the top corners: 0.21% (order 1.87).
- Pe 200 remedy hard: max error 0.137, 0.164, 0.098; final loss 3.7e-03, 9.6e-05, 6.1e-05
- Pe 200 remedy clustered: max error 1.006, 1.011, 1.006; final loss 1.1e-05, 1.5e-05, 3.9e-06
- Pe 200 remedy hard_clustered: max error 1.010, 1.015, 1.008; final loss 2.1e-06, 1.5e-06, 7.6e-07
- Pe 200 failed seed 0: c = 0.399 + 0.201 x; residual loss 0.040, boundary loss 0.160
- Pe 200 failed seed 1: c = 0.399 + 0.201 x; residual loss 0.040, boundary loss 0.160
- Pe 200 failed seed 2: c = 0.399 + 0.201 x; residual loss 0.040, boundary loss 0.160
