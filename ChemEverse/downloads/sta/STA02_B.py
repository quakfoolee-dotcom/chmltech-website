"""ChemEverse STA02_B | Separate shifts before pooling
A coating line reports dry mass per area. Can one coefficient of variation describe both shifts?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
first = np.array([48, 50, 49, 49], dtype=float)  # Morning (g/m²)
last = np.array([54, 55, 56, 55], dtype=float)  # Evening (g/m²)
if not (
    first.shape == (4,) and np.all(np.isfinite(first))
    and last.shape == (4,) and np.all(np.isfinite(last))
    and np.mean(np.r_[first,last])>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Compare the two shift means in chronological order.
delta = np.mean(last)-np.mean(first)

# Divide total squared deviations from the combined mean by n minus one.
var = np.var(np.r_[first,last],ddof=1)

# Divide sample SD by the positive combined mean and multiply by 100.
cv = 100*math.sqrt(var)/np.mean(np.r_[first,last])

# Reconcile with the corresponding Excel sheet.
print("Evening minus morning (g/m²) =", delta if isinstance(delta, str) else f"{delta:.2f}")
print("Combined variance (g²/m⁴) =", var if isinstance(var, str) else f"{var:.2f}")
print("Combined CV (%) =", cv if isinstance(cv, str) else f"{cv:.1f}")

# Experiment: Subtract six from each evening reading.
