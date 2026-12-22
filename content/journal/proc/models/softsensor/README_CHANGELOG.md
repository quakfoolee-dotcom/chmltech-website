# Soft sensors when lab samples are few — Chmltech Online Journal, Vol. 106, Issue 44

Companion files for *Soft Sensors When Lab Samples Are Few: How Many Lab Results a Model Needs, and When to Recalibrate It*, paper A4 of the series "AI for smart manufacturing".

| File | What it is |
|---|---|
| `softsensor_V2.py` | The model: simulated plant histories, lab sampling with turnaround, lab-only baselines (last result, mean of past results), PLS, gradient-boosted trees and a small neural network, the bias update, weekly and CUSUM-triggered retraining, and all experiments. |
| `results_V2.json` | Output as used in the paper, with per-history values. |
| `tesim_src/` | Tennessee Eastman simulator in Fortran: Downs and Vogel's process under the control structure of Lyman and Georgakis as coded by Russell, Chiang and Braatz (University of Illinois licence, `LICENSE`), in the subroutine version of Xavier and de Seixas, from M. M. Câmara's tep2py wrapper (MIT, `LICENSE_tep2py_MIT`), with two changes by Chmltech marked in the code: a settable random seed and a slow loss of catalyst activity. |

**Build the simulator once** (needs gfortran, and `pip install meson ninja`):

    cd tesim_src
    python3 -m numpy.f2py -c temain_mod.f teprob.f -m tesim only: temain

**Run**

    python3 softsensor_V2.py           # about 10-20 minutes on two cores the first time (simulating the plant histories); under a minute once cached
    python3 softsensor_V2.py --quick   # two histories, fewer settings

Plant histories are cached in `cache_V1/`. Histories in which the simulated plant shuts itself down are skipped and replaced from a fixed list of seeds.

**Change the settings** at the top of the file: `LAB_EVERY_H` (default 8), `LAB_DELAY_H` (2), `TARGET` (column of the measurement used as the lab value; default 34, the share of product G in the purge), the catalyst loss, the bias update weight `LAM` (0.1) and the numbers of lab results `NS`.

**Your own plant.** Replace `history()` with a loader that returns your historian's signals at a steady rate and your lab results with their sampling times; the estimators, bias update and CUSUM rule work unchanged.

**What it is not.** The plant is simulated, its purge composition swings with a period of about four hours (the control loops' response to the feed variation), and its signals are clean, so the soft sensor's advantage over lab-only estimates is a best case. The target was chosen because the logged signals explain it; most product compositions are explained poorly. The base-case lab value is the analyzer reading; a lab-error check adds random error.

## Changelog
- V1 (Dec 15 2026): first issue.
- V2 (Dec 17 2026, README corrected after the reference check): after the red team, with Draft V2 of the paper. Mean-of-past-lab-results baseline; bias weight 0.1; high-loss scoring over the whole test with false alarms; CUSUM noise scale from cross-validated errors and a no-drift run; lab-error and fixed-sample lab-frequency checks; per-history values; predictability of all compositions.
