"""ChemEverse STA10_A | Separate pressure from temperature
Pressure rose as the feed warmed. How much of the pooled pressure slope survives adjustment for temperature?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
x = np.array([0.8, 0.8, 1.2, 1.2, 1.6, 1.6], dtype=float)  # Pressure (bar)
z = np.array([19, 20, 21, 20, 22, 23], dtype=float)  # Temperature (°C)
y = np.array([20, 21, 26, 24, 30, 32], dtype=float)  # Flux (L/(m²·h))
if not (
    x.shape == (6,) and np.all(np.isfinite(x))
    and z.shape == (6,) and np.all(np.isfinite(z))
    and y.shape == (6,) and np.all(np.isfinite(y))
    and np.var(x)>0 and np.var(z)>0 and abs(np.corrcoef(x,z)[0,1])<1-1e-12
    and np.linalg.matrix_rank(np.column_stack([np.ones(len(x)),x,z]))==3
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Regress flux on pressure alone.
raw = stats.linregress(x,y).slope

# Estimate how quickly the second predictor changes with pressure.
temp = stats.linregress(x,z).slope

# Remove the linear pressure component from temperature and flux, then regress their residuals.
bt = np.linalg.lstsq(np.column_stack([np.ones(len(x)),x,z]),y,rcond=None)[0][2]

# Subtract the temperature contribution to the pooled slope.
bp = raw-temp*bt

# Reconcile with the corresponding Excel sheet.
print("Pooled flux per bar =", raw if isinstance(raw, str) else f"{raw:.3f}")
print("Temperature rise per bar =", temp if isinstance(temp, str) else f"{temp:.2f}")
print("Adjusted flux per °C =", bt if isinstance(bt, str) else f"{bt:.3f}")
print("Adjusted flux per bar =", bp if isinstance(bp, str) else f"{bp:.3f}")

# Experiment: Change the last temperature and compare adjusted coefficients.
