"""ChemEverse STA15_A | Recover four factorial coefficients
Pressure spans 0.8 to 1.6 bar and velocity spans 0.6 to 1.2 m/s. Estimate effects from the three matched lots in flux units.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
ll = np.array([23, 24, 25], dtype=float)  # Low P, low v
hl = np.array([26, 26, 26], dtype=float)  # High P, low v
lh = np.array([27, 28, 29], dtype=float)  # Low P, high v
hh = np.array([36, 38, 40], dtype=float)  # High P, high v
if not (
    ll.shape == (3,) and np.all(np.isfinite(ll))
    and hl.shape == (3,) and np.all(np.isfinite(hl))
    and lh.shape == (3,) and np.all(np.isfinite(lh))
    and hh.shape == (3,) and np.all(np.isfinite(hh))
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Subtract low-pressure flux at the same low velocity.
slow = np.mean(hl-ll)

# Repeat at high velocity.
fast = np.mean(hh-lh)

# Average the balanced corner data.
grand = np.mean(np.r_[ll,hl,lh,hh])

# Divide the mean gain by the coded span of two.
pressure = (slow+fast)/4

# Subtract low-velocity cell means from high-velocity means and divide by four.
vel = np.mean(lh+hh-ll-hl)/4

# Find the change in pressure response when velocity increases.
difference = fast-slow

# The factorial effect uses half the difference of conditional gains.
effect = difference/2

# Divide the effect by two for the signed product term.
coef = effect/2

# Reconcile with the corresponding Excel sheet.
print("Pressure gain at low velocity =", slow if isinstance(slow, str) else f"{slow:.2f}")
print("Pressure gain at high velocity =", fast if isinstance(fast, str) else f"{fast:.2f}")
print("Intercept =", grand if isinstance(grand, str) else f"{grand:.2f}")
print("Coded pressure coefficient =", pressure if isinstance(pressure, str) else f"{pressure:.2f}")
print("Coded velocity coefficient =", vel if isinstance(vel, str) else f"{vel:.2f}")
print("Difference of gains =", difference if isinstance(difference, str) else f"{difference:.2f}")
print("Interaction effect =", effect if isinstance(effect, str) else f"{effect:.2f}")
print("Interaction coefficient =", coef if isinstance(coef, str) else f"{coef:.2f}")

# Experiment: Raise all high-pressure readings by 2 and check which coefficients change.
