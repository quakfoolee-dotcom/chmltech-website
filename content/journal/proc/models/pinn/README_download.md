# A physics-informed neural network against a conventional solver — model package

Chmltech Online Journal, Vol. 106 (PINN paper). Everything behind the paper's numbers, figures and live figure.

## What is here
- `pinn/pinn1d.py` — the one-dimensional boundary-layer test, c' = c''/Pe on 0 < x < 1: PINN runs (forward and inverse), finite-difference solves, least-squares fit.
- `pinn/cav_foam.py` — the lid-driven cavity at Re = 100 in OpenFOAM v1912 (simpleFoam), post-processing against Ghia et al. (1982), and the conventional inverse search for Re.
- `pinn/pinn_cav.py` — the cavity PINN (forward, two wall weights; inverse), resumable with checkpoints.
- `pinn/run1d.sh`, `pinn/run_cav.sh`, `pinn/job.sh`, `pinn/queue1d*.txt` — the drivers that ran everything (each run is skipped if its result file exists).
- `pinn/runs/` — every run's result: errors, CPU time, training history; `cav_*.npz` hold the PINN cavity fields on a 51 × 51 grid; `machine.json` records the computer and software.
- `pinn/cases/` — the OpenFOAM cases: set-up files, `run.json`, `post.json`, `field.npz` (cell-centre velocities) and gzipped solver logs. `re<Re>_n64` are the solves made by the inverse search.
- `pinn/summarise.py` → `pinn/results.json`; `pinn/results_md.py` → `pinn/RESULTS.md`; `pinn/verify_numbers.py` checks the paper's numbers.
- `pinn/pinn_appendix.py` — the paper's appendix: a PINN in about fifty lines.

## Reproduce
- Rebuild the results from the shipped runs (Python 3 with NumPy and SciPy): `cd pinn && python3 summarise.py` — the result is identical to the shipped `results.json`.
- Re-run a PINN (needs PyTorch, CPU is enough): delete its file in `runs/` and run, for example, `python3 pinn1d.py fwd f_pe50_s0 50 0` or `python3 pinn_cav.py base 0`. Results depend slightly on the PyTorch version and the processor.
- Re-run OpenFOAM (needs OpenFOAM v1912): delete `cases/re100_n64/run.json` and run `python3 cav_foam.py post re100_n64`.

## Notes
- All runs used one processor core and no GPU. Times are CPU seconds of the training or solving process.
- Errors in the boundary-layer test are measured at 2,001 points; finite-difference values between nodes are interpolated linearly.
