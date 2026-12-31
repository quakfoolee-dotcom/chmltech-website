"""ChemEverse STA15_B | Use lot contrasts for uncertainty
Construct a 95% interval for the population mean interaction effect, assuming independent, approximately normal lot effects.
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

# Take half the change in pressure gain across velocities within that lot.
d0 = (hh[0]-lh[0]-hl[0]+ll[0])/2

# Take half the change in pressure gain across velocities within that lot.
d1 = (hh[1]-lh[1]-hl[1]+ll[1])/2

# Take half the change in pressure gain across velocities within that lot.
d2 = (hh[2]-lh[2]-hl[2]+ll[2])/2

# Average the three independent lot effects.
avg = np.mean([d0,d1,d2])

# Use two degrees of freedom and the SE across lot effects.
half = stats.t.ppf(.975,2)*np.std([d0,d1,d2],ddof=1)/math.sqrt(3)

# Subtract the margin from the estimated interaction.
low = avg-half

# Add the margin to the estimate.
high = avg+half

# Reconcile with the corresponding Excel sheet.
print("Interaction in lot 1 =", d0 if isinstance(d0, str) else f"{d0:.2f}")
print("Interaction in lot 2 =", d1 if isinstance(d1, str) else f"{d1:.2f}")
print("Interaction in lot 3 =", d2 if isinstance(d2, str) else f"{d2:.2f}")
print("Mean interaction =", avg if isinstance(avg, str) else f"{avg:.2f}")
print("95% half-width =", half if isinstance(half, str) else f"{half:.2f}")
print("Lower interaction =", low if isinstance(low, str) else f"{low:.2f}")
print("Upper interaction =", high if isinstance(high, str) else f"{high:.2f}")

# Experiment: Increase the final high-high value by 4. Does stronger average interaction imply better precision?
