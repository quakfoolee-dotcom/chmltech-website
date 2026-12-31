"""ChemEverse STA09_B | Diagnose an influential endpoint
A calibration technician suspects a single high reading distorts the fit. Compare full and leave-last-out slopes.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
x = np.array([0, 1, 2, 3, 4, 5], dtype=float)  # Reference pressure (bar)
y = np.array([4.1, 7.1, 10.6, 13.4, 16.9, 22.0], dtype=float)  # Signal (mA)
if not (
    x.shape == (6,) and np.all(np.isfinite(x))
    and y.shape == (6,) and np.all(np.isfinite(y))
    and len(x)==len(y) and np.var(x)>0 and np.var(x[:-1])>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Divide the centred cross-product by the centred sum of squares of pressure.
slope = stats.linregress(x,y).slope

# Refit after excluding the last observation for diagnosis only.
trim = stats.linregress(x[:-1],y[:-1]).slope

# Subtract the reduced fit from the original slope.
change = slope-trim

# Use distance from mean pressure relative to total pressure spread.
lever = 1/len(x)+(x[-1]-np.mean(x))**2/np.sum((x-np.mean(x))**2)

# Reconcile with the corresponding Excel sheet.
print("Slope (mA/bar) =", slope if isinstance(slope, str) else f"{slope:.3f}")
print("Slope without endpoint =", trim if isinstance(trim, str) else f"{trim:.3f}")
print("Slope change (mA/bar) =", change if isinstance(change, str) else f"{change:.3f}")
print("Endpoint leverage =", lever if isinstance(lever, str) else f"{lever:.3f}")

# Experiment: Make the final current 20 mA. Which metric stays fixed?
