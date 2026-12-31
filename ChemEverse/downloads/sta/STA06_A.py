"""ChemEverse STA06_A | Test a worthwhile heat saving
A retrofit saves steam. Compare evidence for an improvement with evidence that mean savings exceed the economic threshold.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
x = np.array([4, 7, 5, 9, 3, 8, 6, 6], dtype=float)  # Savings (kg/h)
goal = 5  # Required gain (kg/h)
alpha = 0.05  # Upper-tail risk
if not (
    x.shape == (8,) and np.all(np.isfinite(x))
    and math.isfinite(goal)
    and math.isfinite(alpha)
    and 0<alpha<.5 and np.std(x)>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Use one net saving per independently matched shift.
mean = np.mean(x)

# Estimate the standard error across shifts.
se = np.std(x,ddof=1)/math.sqrt(len(x))

# Measure distance from zero in standard errors.
t0 = mean/se

# Measure distance from the useful effect with the same SE.
tg = (mean-goal)/se

# For a one-sided test, double alpha in the legacy two-tailed TINV function.
crit = stats.t.ppf(1-alpha,len(x)-1)

# Compare this lower bound with each proposed reference value.
lower = mean-crit*se

# Reconcile with the corresponding Excel sheet.
print("Mean saving (kg/h) =", mean if isinstance(mean, str) else f"{mean:.2f}")
print("SE (kg/h) =", se if isinstance(se, str) else f"{se:.3f}")
print("Statistic against zero =", t0 if isinstance(t0, str) else f"{t0:.3f}")
print("Statistic against target =", tg if isinstance(tg, str) else f"{tg:.3f}")
print("Critical t =", crit if isinstance(crit, str) else f"{crit:.3f}")
print("Lower bound (kg/h) =", lower if isinstance(lower, str) else f"{lower:.2f}")

# Experiment: Find the largest threshold just below the lower bound.
