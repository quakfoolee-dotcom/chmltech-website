"""ChemEverse STA18_A | Fit a balanced quadratic response surface
The nine means from exploration.csv are ordered by x then z, each from −1 to +1. Fit flux on 1, x, z, xz, x² and z².
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
y = np.array([24, 28.2, 28, 26.85, 33, 35.05, 26, 33.9, 38], dtype=float)  # Flux mean (L/(m²·h))
if not (
    y.shape == (9,) and np.all(np.isfinite(y))
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Subtract low from high pressure means and divide by two coded units.
bx = (np.mean(y[6:])-np.mean(y[:3]))/2

# Use the same contrast across velocity levels.
bz = (np.mean(y[2::3])-np.mean(y[0::3]))/2

# Only the corners have nonzero signed products.
bxz = (y[0]-y[2]-y[6]+y[8])/4

# Subtract centre-pressure mean from the average of the two outer pressure means.
bxx = (np.mean(y[:3])+np.mean(y[6:]))/2-np.mean(y[3:6])

# Repeat the second-difference calculation across velocities.
bzz = (np.mean(y[0::3])+np.mean(y[2::3]))/2-np.mean(y[1::3])

# The grid average of each squared coordinate is two thirds. Subtract the mean quadratic contribution.
b0 = np.mean(y)-(2/3)*(bxx+bzz)

# All predictor terms are unity at the high-pressure, high-velocity corner.
hat = b0+bx+bz+bxz+bxx+bzz

# Reconcile with the corresponding Excel sheet.
print("Pressure slope =", bx if isinstance(bx, str) else f"{bx:.3f}")
print("Velocity slope =", bz if isinstance(bz, str) else f"{bz:.3f}")
print("Interaction coefficient =", bxz if isinstance(bxz, str) else f"{bxz:.3f}")
print("Pressure curvature =", bxx if isinstance(bxx, str) else f"{bxx:.3f}")
print("Velocity curvature =", bzz if isinstance(bzz, str) else f"{bzz:.3f}")
print("Model intercept =", b0 if isinstance(b0, str) else f"{b0:.3f}")
print("High-high fitted flux =", hat if isinstance(hat, str) else f"{hat:.2f}")

# Experiment: Raise the centre observation by one. Inspect which fitted slopes remain stable.
