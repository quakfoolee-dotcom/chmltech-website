"""ChemEverse STA05_B | Estimate a rare defect rate
One seal failed a pressure test. Construct the two-sided Wilson interval for an independent binomial sample.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
k = 1  # Failed seals
n = 40  # Tested seals
alpha = 0.05  # Combined tail probability
if not (
    math.isfinite(k)
    and math.isfinite(n)
    and math.isfinite(alpha)
    and n%1==0 and k%1==0
    and n>0 and 0<=k<=n and 0<alpha<1
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Divide failures by completed tests.
p = k/n

# Use the two-sided normal score.
z = stats.norm.ppf(1-alpha/2)

# Invert the binomial score inequality to shift the centre away from the boundary.
centre = (p+z**2/(2*n))/(1+z**2/n)

# Include the small-sample correction under the square root.
half = z*math.sqrt(p*(1-p)/n+z**2/(4*n**2))/(1+z**2/n)

# Subtract the half-width and remove numerical roundoff below zero.
low = max(0,centre-half)

# Add the half-width and cap numerical roundoff at one.
high = min(1,centre+half)

# Reconcile with the corresponding Excel sheet.
print("Observed fraction =", p if isinstance(p, str) else f"{p:.4f}")
print("Normal multiplier =", z if isinstance(z, str) else f"{z:.3f}")
print("Wilson centre =", centre if isinstance(centre, str) else f"{centre:.4f}")
print("Wilson half-width =", half if isinstance(half, str) else f"{half:.4f}")
print("Lower fraction =", low if isinstance(low, str) else f"{low:.4f}")
print("Upper fraction =", high if isinstance(high, str) else f"{high:.4f}")

# Experiment: Set failures to zero. Why is the upper confidence limit still positive?
