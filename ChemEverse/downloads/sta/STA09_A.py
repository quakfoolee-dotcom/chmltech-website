"""ChemEverse STA09_A | Fit a pressure transmitter
A calibration bench applies known pressures. What output current should appear at a new in-range setting?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
x = np.array([0, 1, 2, 3, 4, 5], dtype=float)  # Reference pressure (bar)
y = np.array([4.1, 7.1, 10.6, 13.4, 16.9, 19.9], dtype=float)  # Signal (mA)
setting = 2.5  # New pressure (bar)
if not (
    x.shape == (6,) and np.all(np.isfinite(x))
    and y.shape == (6,) and np.all(np.isfinite(y))
    and math.isfinite(setting)
    and len(x)==len(y) and np.var(x)>0 and min(x)<=setting<=max(x)
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Divide the centred cross-product by the centred sum of squares of pressure.
slope = stats.linregress(x,y).slope

# Subtract slope times mean pressure from mean signal.
offset = np.mean(y)-slope*np.mean(x)

# Substitute pressure into the fitted line.
signal = offset+slope*setting

# Divide the sum of squared residuals by n minus two and take its square root.
rse = math.sqrt(np.sum((y-offset-slope*x)**2)/(len(x)-2))

# Reconcile with the corresponding Excel sheet.
print("Slope (mA/bar) =", slope if isinstance(slope, str) else f"{slope:.3f}")
print("Intercept (mA) =", offset if isinstance(offset, str) else f"{offset:.3f}")
print("Mean signal (mA) =", signal if isinstance(signal, str) else f"{signal:.2f}")
print("Residual SD (mA) =", rse if isinstance(rse, str) else f"{rse:.3f}")

# Experiment: Change only the final standard output and inspect the slope.
