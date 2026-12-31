"""ChemEverse STA16_A | Expose an aliased estimate
In an eight-run half fraction D = ABC, what happens to an AB estimate if CD also contributes?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
ab = 3  # True AB coefficient
cd = -2  # True CD coefficient
mean = 25  # Intercept
if not (
    math.isfinite(ab)
    and math.isfinite(cd)
    and math.isfinite(mean)
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Because CD equals AB, both product terms are positive in these rows.
same = mean+ab+cd

# Both product signs reverse together.
other = mean-ab-cd

# Half the signed response difference estimates the sum of coefficients.
confounded = (same-other)/2

# Compare the apparent coefficient with the known simulation input.
bias = confounded-ab

# Reconcile with the corresponding Excel sheet.
print("Mean when AB is positive =", same if isinstance(same, str) else f"{same:.2f}")
print("Mean when AB is negative =", other if isinstance(other, str) else f"{other:.2f}")
print("Apparent AB coefficient =", confounded if isinstance(confounded, str) else f"{confounded:.2f}")
print("Bias if attributed to AB alone =", bias if isinstance(bias, str) else f"{bias:.2f}")

# Experiment: Set CD equal and opposite to AB. What signal remains?
