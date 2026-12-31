"""ChemEverse STA16_B | Use a complementary half fraction
The team adds the opposite eight settings D = −ABC. Resolve two interaction coefficients from the paired fractions.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
plus = 1  # AB coefficient when D = ABC
minus = 5  # AB coefficient when D = −ABC
cost = 210  # Cost per additional run (CAD)
if not (
    math.isfinite(plus)
    and math.isfinite(minus)
    and math.isfinite(cost)
    and cost>=0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Average the observed sum and difference to cancel CD.
ab = (plus+minus)/2

# Use half their difference to cancel AB.
cd = (plus-minus)/2

# Multiply the cost by the eight complementary runs.
expense = 8*cost

# Reconcile with the corresponding Excel sheet.
print("Resolved AB coefficient =", ab if isinstance(ab, str) else f"{ab:.2f}")
print("Resolved CD coefficient =", cd if isinstance(cd, str) else f"{cd:.2f}")
print("Additional cost (CAD) =", expense if isinstance(expense, str) else f"${expense:,.0f}")

# Experiment: Set both estimates equal. What does this imply for CD?
