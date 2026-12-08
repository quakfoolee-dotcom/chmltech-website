# PINN paper — status (models/pinn)
All runs are finished (Dec 8 2026): 1D forward sweep, hyperparameter grid, Pe 200 with 2,001 points, 1D inverse, OpenFOAM
Re 100 at 32/64/128, the conventional cavity inverse search (9 solves on 64 x 64), and 10 cavity PINN runs (base, bc10,
inv x 3 seeds; long x 1). results.json, RESULTS.md, figures, live figure, paper JSON, PDF, cover and zip are built.

Re-run from scratch: `./run1d.sh`, `nohup ./run1d.sh` style drivers skip finished runs; `./run_cav.sh` and `./wait_long.sh`
for the cavity (PINN runs checkpoint every 1,000 steps in runs/*.pt and resume after a restart).
Integration: set ISSUE in content/journal/proc/paper_v106_i35.py to the next free issue number, rebuild the JSON and
re-print the PDF (its file name carries the issue number); nothing else in the package carries the number.

## Red-team round (Dec 8 2026, report content/cfd/redteam/journal_pinn.md)
- Done: noise-free 64 x 64 and noisy 128 x 128 inverse searches (runs/inv_cav_foam_n64_nf.json, _n128.json); Pe 200 remedies
  (runs/r_m{1,2,3}_s*.json: hard BCs, clustered points, both); text, figures, live figure, preview paths, verify checks.
- Done (Dec 8 2026): cavity inverse PINN, L-BFGS cap 10,000, seeds 0-2: Re 106.4 / 111.0 / 103.4 (3.4-11.0% high), field error 3.4-4.4%,
  CPU 28-37 min; seed 2 hit the cap, seeds 0 and 1 stopped on a line-search stall; Re still drifting 0.5-1.1 per 1,000 evaluations.
  summarise, RESULTS.md, figures, live figure, JSON, PDF (21 pp), preview, zip (4.1 MB) rebuilt; verify_numbers ALL PASS (repo and
  clean unzip); headless 1280/390 clean. Nothing running. Remaining: red-team confirmation pass; set ISSUE at integration.
