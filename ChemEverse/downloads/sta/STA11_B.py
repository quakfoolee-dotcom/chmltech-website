"""ChemEverse STA11_B | Challenge a linear flux law
Compare fixed linear and saturating models against independent observed fluxes. Which has lower raw-scale prediction error?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
p = np.array([0.5, 1, 1.5, 2], dtype=float)  # Pressure (bar)
y = np.array([16, 25, 30, 34], dtype=float)  # Flux (L/(m²·h))
m = 20  # Linear gain per bar
cap = 50  # Limiting flux
k = 1  # Half-pressure (bar)
if not (
    p.shape == (4,) and np.all(np.isfinite(p))
    and y.shape == (4,) and np.all(np.isfinite(y))
    and math.isfinite(m)
    and math.isfinite(cap)
    and math.isfinite(k)
    and len(p)==len(y)==4 and min(p)>0 and k>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Multiply limiting flux by pressure divided by pressure plus the half-pressure.
_hat0 = cap*p[0]/(k+p[0])

# Multiply limiting flux by pressure divided by pressure plus the half-pressure.
_hat1 = cap*p[1]/(k+p[1])

# Multiply limiting flux by pressure divided by pressure plus the half-pressure.
_hat2 = cap*p[2]/(k+p[2])

# Multiply limiting flux by pressure divided by pressure plus the half-pressure.
_hat3 = cap*p[3]/(k+p[3])

# Square each raw-scale linear residual, average and take the square root.
linear = math.sqrt(np.mean((y-m*p)**2))

# Use the same four validation points for the alternative model.
sat = math.sqrt(np.mean((y-cap*p/(k+p))**2))

# Reconcile with the corresponding Excel sheet.
print("Linear RMSE =", linear if isinstance(linear, str) else f"{linear:.3f}")
print("Saturating RMSE =", sat if isinstance(sat, str) else f"{sat:.3f}")

# Experiment: Double the half-pressure and compare the prediction errors.
