"""ChemEverse STA10_B | Quantify collinearity
Estimate the penalty for using two correlated predictors when estimating a pressure slope.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
x = np.array([0.8, 0.8, 1.2, 1.2, 1.6, 1.6], dtype=float)  # Pressure (bar)
z = np.array([19, 20, 21, 20, 22, 23], dtype=float)  # Temperature (°C)
base = 0.6  # Orthogonal slope SE
if not (
    x.shape == (6,) and np.all(np.isfinite(x))
    and z.shape == (6,) and np.all(np.isfinite(z))
    and math.isfinite(base)
    and np.var(x)>0 and np.var(z)>0 and abs(np.corrcoef(x,z)[0,1])<1-1e-12 and base>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Measure the linear association between pressure and temperature.
r = np.corrcoef(x,z)[0,1]

# Two predictors leave a fraction 1 minus r squared of pressure variation available for estimation.
vif = 1/(1-r*r)

# Scale the reference standard error by the square root of the variance penalty, holding error variance fixed.
adjusted = base*math.sqrt(vif)

# Reconcile with the corresponding Excel sheet.
print("Correlation =", r if isinstance(r, str) else f"{r:.3f}")
print("Variance inflation factor =", vif if isinstance(vif, str) else f"{vif:.2f}")
print("Inflated slope SE =", adjusted if isinstance(adjusted, str) else f"{adjusted:.3f}")

# Experiment: Permute the temperature sequence to reduce the absolute correlation.
