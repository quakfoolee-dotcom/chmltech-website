"""ChemEverse STA03_A | Interpret a positive quality alarm
An analyser flags off-spec batches. What fraction of alarms indicate true defects?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
p = 0.02  # Defect fraction
sens = 0.95  # Detection probability
fp = 0.04  # False alarm probability
if not (
    math.isfinite(p)
    and math.isfinite(sens)
    and math.isfinite(fp)
    and 0<=p<=1 and 0<=sens<=1 and 0<=fp<=1 and p*sens+(1-p)*fp>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Multiply prevalence by conditional detection probability.
hits = p*sens

# Multiply the conforming fraction by its conditional alarm probability.
false = (1-p)*fp

# Divide true alarms by all alarms.
ppv = hits/(hits+false)

# Reconcile with the corresponding Excel sheet.
print("True alarms per batch =", hits if isinstance(hits, str) else f"{hits:.4f}")
print("False alarms per batch =", false if isinstance(false, str) else f"{false:.4f}")
print("Defect given alarm =", ppv if isinstance(ppv, str) else f"{ppv:.3f}")

# Experiment: Increase prevalence to 0.10.
