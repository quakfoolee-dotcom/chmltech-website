"""ChemEverse STA04_A | Sample a skewed flux population
An independent sample comes from a right-skewed distribution with finite variance. What does quadrupling the run count buy?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
sigma = 8  # Population SD (L/(m²·h))
n = 16  # Initial runs
multiple = 4  # Run count multiplier
if not (
    math.isfinite(sigma)
    and math.isfinite(n)
    and math.isfinite(multiple)
    and n%1==0 and (n*multiple)%1==0
    and sigma>0 and n>0 and multiple>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Divide population SD by the square root of independent sample size.
se = sigma/math.sqrt(n)

# Use the new total sample size under the same variance model.
more = sigma/math.sqrt(n*multiple)

# Compare precision at the two run counts.
ratio = more/se

# Reconcile with the corresponding Excel sheet.
print("Initial SE =", se if isinstance(se, str) else f"{se:.3f}")
print("New SE =", more if isinstance(more, str) else f"{more:.3f}")
print("New SE / initial SE =", ratio if isinstance(ratio, str) else f"{ratio:.2f}")

# Experiment: Find the multiplier that divides the SE by three.
