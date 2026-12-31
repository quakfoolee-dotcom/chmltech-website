"""ChemEverse STA08_A | Budget a first trial with a normal approximation
How many split lots might be required if variance were known? Use a one-sided design.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
mu = 5.00  # Alternative gain (L/(m²·h))
goal = 3.00  # Required gain (L/(m²·h))
sd = 2.50  # Paired SD (L/(m²·h))
alpha = 0.05  # Upper-tail risk
target = 0.8  # Target power
cost = 240  # Cost per run (CAD)
if not (
    math.isfinite(mu)
    and math.isfinite(goal)
    and math.isfinite(sd)
    and math.isfinite(alpha)
    and math.isfinite(target)
    and math.isfinite(cost)
    and mu>goal and sd>0 and 0<alpha<.5 and .5<target<1 and cost>=0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Divide the gain beyond the threshold by paired SD.
effect = (mu-goal)/sd

# Add the significance and power quantiles.
z = stats.norm.ppf(1-alpha)+stats.norm.ppf(target)

# Square the ratio and round upward to a complete pair.
pairs = math.ceil((z/effect)**2)

# Plan two runs per independent lot.
total = 2*cost*pairs

# Reconcile with the corresponding Excel sheet.
print("Standardized margin =", effect if isinstance(effect, str) else f"{effect:.3f}")
print("Sum of normal quantiles =", z if isinstance(z, str) else f"{z:.3f}")
print("Approximate pairs =", pairs if isinstance(pairs, str) else f"{pairs:.0f}")
print("Initial budget (CAD) =", total if isinstance(total, str) else f"${total:,.0f}")

# Experiment: Recalculate with a paired SD of 3.0.
