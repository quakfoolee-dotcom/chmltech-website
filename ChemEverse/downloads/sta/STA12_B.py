"""ChemEverse STA12_B | Detect an optimistic validation score
A model has been evaluated on familiar lots and on unseen lots. How different are the errors?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
known = np.array([0.3, -0.5, 0.2, -0.2], dtype=float)  # Familiar lot error (kg/h)
new = np.array([1.8, -1.6, 1.4, -1.2], dtype=float)  # Unseen lot error (kg/h)
if not (
    known.shape == (4,) and np.all(np.isfinite(known))
    and new.shape == (4,) and np.all(np.isfinite(new))
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Compute root mean squared error on measurements from familiar lots.
rm1 = math.sqrt(np.mean(known**2))

# Apply the same scoring rule to lots excluded from fitting.
rm2 = math.sqrt(np.mean(new**2))

# Report the increase with its original units.
diff = rm2-rm1

# Reconcile with the corresponding Excel sheet.
print("Familiar RMSE (kg/h) =", rm1 if isinstance(rm1, str) else f"{rm1:.3f}")
print("Fresh RMSE (kg/h) =", rm2 if isinstance(rm2, str) else f"{rm2:.3f}")
print("RMSE increase (kg/h) =", diff if isinstance(diff, str) else f"{diff:.3f}")

# Experiment: Change the sign of each unseen error. Which diagnostic would notice?
