# CFD surrogate model (Chmltech Online Journal, Vol. 106, Issue 25)

Surrogates of the power number Np and pumping number Nq of a four-blade pitched blade turbine in reactor R-101
(10 m³, T = H = 2.34 m, four baffles, 84 rpm), as functions of blade angle (30–60°), D/T (0.25–0.50) and C/T (0.20–0.50).
The dataset was solved with the Issue 24 stirred-reactor model (OpenFOAM v1912, steady MRF, standard k–ε, 90° sector) at its
coarse mesh level; the scripts in `stirred/` are that model, unchanged.

## Requirements
- OpenFOAM v1912 (Ubuntu/Debian `openfoam` package; `source /usr/share/openfoam/etc/bashrc`) to rerun cases
- Python 3 with NumPy, SciPy and scikit-learn (1.9 used) for the surrogates

## Files
- `design.py` → `design.json`: the cases (anchor, 32 Sobol training points, 8 held-out, 4 extrapolations; `active.py` adds 8, `add_check.py` adds 1)
- `sim.py <id>`: one case (geometry, mesh, segmented solve to the Issue 24 stopping test, post-processing, midway-plane field) → `cases/<id>/result.json`
- `batch.py --all` or `batch.py <id> ...`: resumable runner (skips finished cases; start one per core)
- `surrogates.py`: Gaussian process, quadratic response surface, neural network, published values
- `analyse.py` → `results.json`: accuracy, calibration, extrapolation, learning curve, active learning, timing, optimum
- `pod.py` → `pod.json`: POD field surrogate
- `gp_models.json`: the trained Gaussian processes as plain JSON; `surrogate_appendix.py` predicts from it
- `dataset/`: every case's result (`summary.csv` and one JSON per case, including the midway-plane velocity as a fraction of the tip speed, arrays [r][z])
- `RESULTS.md`: every number quoted in the paper and where it comes from

## Rerun
```
python3 design.py
python3 batch.py --all &   python3 batch.py --all &     # two cores; about 10 min of one core per case
python3 active.py          # after the first 16 Sobol cases
python3 analyse.py && python3 add_check.py && python3 batch.py pbt_v01 && python3 analyse.py
python3 pod.py
```

## Limits
Coarse mesh (power numbers read low against finer meshes; see the paper), steady frozen-rotor MRF, k–ε, zero-thickness
blades, one impeller family and one tank. Cases that did not meet the stopping test within 5,000 iterations were rejected
and are kept in the dataset with `settled: false`.

Quak Foo Lee, Chmltech Ltd., Vancouver, BC. Released with the paper for reuse; cite the paper.
