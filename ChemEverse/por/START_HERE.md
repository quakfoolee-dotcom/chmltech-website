# ChemEverse Graduate POR
## Advanced Porous Media, Capillary Transport & Reactive Transport

Extract everything into one directory. Python 3.11 or later is recommended. Create an isolated environment and run `python -m pip install -r requirements.txt`, then `jupyter lab`. Start with POR01.ipynb. Keep the CSVs in the same folder. Each notebook is self-contained and expects a fresh kernel. Scripts ending in A or B need only standard Python. Run them with e.g. `python POR04A.py`.

Work through the short cases first. One Excel worksheet per case follows the same input and step order as the browser. Inputs are shaded. The downloadable workbook adds headings and annotation around the calculation, so use row labels when comparing it with the compact copy-and-paste grid in the lesson. Keep inputs inside the model domain, respect units and change one assumption at a time. Each practice CSV contains three unsolved variants. The review key is separate.

The profile files contain deterministic 401-point solutions. Observations are 25 synthetic records per lesson with independent multiplicative lognormal noise (log SD 0.025), with every fifth row reserved for testing. The calibration estimate is the geometric mean of measured to predicted ratios over the fit records. Compare predictions on the original quantity before reporting engineering accuracy.

## Portfolio
1. POR01–04. Make an inventory, distinguish accessible and mobile pores, estimate uncertainty and rate a core from its pressure drop.
2. POR05–08. Transfer the fitted permeability to a new packing, check for inertial loss and estimate capillary entry and uptake.
3. POR09–12. Choose physically meaningful saturations and boundary conditions. Compare grid convergence in the Richards and fractional flow exercises. Keep the transport and storage definitions separate.
4. POR13–16. Test which resistance dominates. Compare the pulse, thermal-wave and catalyst-pellet time scales before proposing a measurement.
5. POR17–20. Perturb a reconstructed network, fit a model, and defend or reject a manufacturing condition under uncertainty.

## Final submission
For POR19 and POR20 use Validation.csv, an independent synthetic exercise consisting of 40 broad exploratory and 40 near-boundary batches. Rows alternate between broad and focused designs. Every fifth record is a holdout. Readings use independent Gaussian errors in log time, log salt mass and log heat with standard deviations 0.025, 0.055 and 0.030. The common wash contact parameter is unknown to the analyst. Fit on 64 batches and test on 16. The test fraction passing cannot estimate yield in an unselected plant population.

Submit an engineering note, the annotated POR20 notebook and your edited POR_Studio workbook. Use the original 8 L geometry for comparison with the trials. Separate water from nonvolatile solute. Limit the product load to 0.50 g, wash to 35 L and supplied heat to 12 MJ per batch. Compare ideal and incomplete contact. Give the predicted error on test rows, report false passes, bound the feasible drainage endpoint and calculate margin. Identify an independent pilot measurement that could reverse your decision. The heat model is a lumped estimate. Wash time is only part of a cycle.

Assessment out of 100. Allocate 20 to conservation and units, 20 to physical derivation and validity, 20 to computation and verification, 20 to independent validation and uncertainty, and 20 to the operating decision with a falsifiable trial plan. All records are illustrative, with no field deployment claim.
