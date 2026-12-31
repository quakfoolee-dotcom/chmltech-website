"""ChemEverse STA03_B | Model defects and stoppages
Compare the risk of finding a defective part with the risk of an unplanned stoppage in one shift.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
n = 50  # Inspected parts
p = 0.01  # Defect probability
rate = 0.06  # Stops per hour
hours = 8  # Shift length (h)
if not (
    math.isfinite(n)
    and math.isfinite(p)
    and math.isfinite(rate)
    and math.isfinite(hours)
    and n%1==0
    and 0<=p<=1 and n>0 and rate>=0 and hours>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Use the complement of zero defects for independent parts with constant defect probability.
bad = 1-stats.binom.pmf(0,n,p)

# Multiply a stationary event rate by the observation window.
mu = rate*hours

# Subtract the Poisson zero-event probability from one.
stop = 1-stats.poisson.pmf(0,mu)

# Reconcile with the corresponding Excel sheet.
print("At least one defect =", bad if isinstance(bad, str) else f"{bad:.3f}")
print("Expected stops =", mu if isinstance(mu, str) else f"{mu:.2f}")
print("At least one stop =", stop if isinstance(stop, str) else f"{stop:.3f}")

# Experiment: Double the shift duration without changing the number inspected.
