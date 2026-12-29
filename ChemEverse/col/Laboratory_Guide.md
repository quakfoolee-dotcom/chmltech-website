# COL · Advanced Colloid, Surface & Interfacial Engineering

Use Python 3.11 or newer. Extract all files, open a terminal in this directory, run `python -m pip install -r requirements.txt` then `jupyter lab`. Run a numbered notebook from top to bottom. A and B scripts use the standard library and correspond to the two worked examples. In the workbook, edit blue cells and read green cells. Angles are degrees except inside trigonometric functions.

## Version 2 experiments

Each notebook reproduces the two illustrated conditions and includes a new prediction exercise. Edit the trial input list and rerun the challenge cell. Compare with the lesson explanation. In the browser, save a reference curve, change one input and use the same coordinate for both traces. Export the sweep to retain the calculated values.

## Measurements and checks

All datasets are synthetic teaching records. Each profile contains 401 noiseless points at the default controls. Each observations file contains three simulated replicate sweeps with independent zero-mean Gaussian readout error (SD 2.5% of absolute model output plus 1e−7 in output units). These unbounded signals can cross zero. They are not independent physical evidence for a model. Inspect standardized residuals and compare a replicate you withheld. Each practice file contains three questions.

## Design studio

Validation.csv contains 80 independent synthetic records with designated training and validation groups. Growth is percentage increase after 72 h, viscosity is measured at 100 s⁻¹. Inputs refer to one illustrative grade. See COL19 for the empirical model. The studio workbook calculates fresh predictions with Excel or LibreOffice. Check its assumed errors against held-out batches. The last two tests are marginal one-sided bounds. Do not claim 95% joint coverage.

Submit a two-page technical decision and a reproducible calculation file. Compare 5, 10 and 15 wt% with the 2 wt% reference. Report water removed upstream and in the dryer. Include a surface-area estimate, free dispersant assay, prediction intervals, a rejected design and a pilot trial that could overturn the recommendation.

## Assessment out of 100

- 20 for balances, dimensional checks and assumptions
- 20 for the interaction model and particle characterization evidence
- 20 for validation with withheld batches and residual diagnostics
- 20 for a feasible formulation, alternatives and explicit margins
- 20 for a reproducible trial plan, uncertainty and stop criteria
