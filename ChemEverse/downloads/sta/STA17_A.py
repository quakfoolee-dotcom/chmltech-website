"""ChemEverse STA17_A | Read a centre-point departure
Use the four corner means and three centre runs from the pilot. Does a plane through the grand corner mean describe the centre?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
corn = np.array([24, 26, 28, 38], dtype=float)  # Corner means in flux units
centre = np.array([32.2, 33, 33.8], dtype=float)  # Centre runs
if not (
    corn.shape == (4,) and np.all(np.isfinite(corn))
    and centre.shape == (3,) and np.all(np.isfinite(centre))
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Average the four balanced corners. Both linear terms and their interaction cancel.
base = np.mean(corn)

# Average the centre measurements across three lots.
mid = np.mean(centre)

# At the centre both coded coordinates vanish. A gap indicates aggregate curvature or another deviation.
gap = mid-base

# Both squared terms equal one at every corner and zero at the centre.
sumq = -gap

# Reconcile with the corresponding Excel sheet.
print("Average corner flux =", base if isinstance(base, str) else f"{base:.2f}")
print("Average centre flux =", mid if isinstance(mid, str) else f"{mid:.2f}")
print("Centre minus corners =", gap if isinstance(gap, str) else f"{gap:.2f}")
print("Implied sum of curvatures =", sumq if isinstance(sumq, str) else f"{sumq:.2f}")

# Experiment: Increase every corner mean by four. Could opposing curvatures still exist?
