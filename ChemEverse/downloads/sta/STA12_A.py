"""ChemEverse STA12_A | Predict a single calibration reading
Compare uncertainty in the fitted mean and in one new reading under constant normal error variance.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
x = np.array([0, 1, 2, 3, 4, 5], dtype=float)  # Reference pressure (bar)
y = np.array([4.1, 7.1, 10.6, 13.4, 16.9, 19.9], dtype=float)  # Signal (mA)
x0 = 4.5  # Query pressure (bar)
alpha = 0.05  # Combined tail risk
if not (
    x.shape == (6,) and np.all(np.isfinite(x))
    and y.shape == (6,) and np.all(np.isfinite(y))
    and math.isfinite(x0)
    and math.isfinite(alpha)
    and len(x)==len(y) and np.var(x)>0 and 0<alpha<1 and min(x)<=x0<=max(x)
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Divide the centred cross-product by the centred sum of squares of pressure.
slope = stats.linregress(x,y).slope

# Subtract slope times mean pressure from mean signal.
offset = np.mean(y)-slope*np.mean(x)

# Evaluate the fitted line at the query.
pred = offset+slope*x0

# Combine sample size and distance from the calibration centre.
h = 1/len(x)+(x0-np.mean(x))**2/np.sum((x-np.mean(x))**2)

# Estimate the two-sided error scale with n minus two degrees of freedom.
scale = stats.t.ppf(1-alpha/2,len(x)-2)*math.sqrt(np.sum((y-offset-slope*x)**2)/(len(x)-2))

# Use uncertainty in the fitted line only.
cm = scale*math.sqrt(h)

# Add one unit of residual variance for the future observation.
pm = scale*math.sqrt(1+h)

# Reconcile with the corresponding Excel sheet.
print("Slope (mA/bar) =", slope if isinstance(slope, str) else f"{slope:.3f}")
print("Intercept (mA) =", offset if isinstance(offset, str) else f"{offset:.3f}")
print("Expected current (mA) =", pred if isinstance(pred, str) else f"{pred:.2f}")
print("Query leverage =", h if isinstance(h, str) else f"{h:.3f}")
print("t times residual SD =", scale if isinstance(scale, str) else f"{scale:.3f}")
print("Mean half-width (mA) =", cm if isinstance(cm, str) else f"{cm:.3f}")
print("Prediction half-width (mA) =", pm if isinstance(pm, str) else f"{pm:.3f}")

# Experiment: Move the query to the pressure midpoint.
