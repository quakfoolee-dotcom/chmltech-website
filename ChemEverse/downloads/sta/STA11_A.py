"""ChemEverse STA11_A | Check residual drift in time
The fitted model used pressure alone. Do its signed residuals suggest a time-dependent disturbance?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
e = np.array([2, 1.4, 1, 0.5, -0.4, -0.9, -1.6, -2], dtype=float)  # Residual in run order (L/(m²·h))
if not (
    e.shape == (8,) and np.all(np.isfinite(e))
    and len(e)==8 and np.sum(e**2)>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Check average deviation from the fit.
bias = np.mean(e)

# Measure total squared residual size.
sq = np.sum(e**2)

# Compare each residual with the one immediately before it.
delta = np.sum(np.diff(e)**2)

# Normalize squared changes by residual sum of squares.
dw = delta/sq

# Reconcile with the corresponding Excel sheet.
print("Mean residual =", bias if isinstance(bias, str) else f"{bias:.2f}")
print("Residual sum of squares =", sq if isinstance(sq, str) else f"{sq:.2f}")
print("Squared successive changes =", delta if isinstance(delta, str) else f"{delta:.2f}")
print("Durbin–Watson statistic =", dw if isinstance(dw, str) else f"{dw:.3f}")

# Experiment: Interleave positive and negative residuals without changing the set.
