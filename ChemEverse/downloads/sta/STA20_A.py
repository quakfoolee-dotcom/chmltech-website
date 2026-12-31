"""ChemEverse STA20_A | Test the prespecified gain
Use 12 independent paired differences. Does a one-sided 95% lower bound clear the minimum worthwhile gain?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
d = np.array([6, 1, 7, 2, 4, 3, 6, 1, 5, 2, 7, 4], dtype=float)  # Paired gain (L/(m²·h))
goal = 3  # Useful gain
alpha = 0.05  # Upper-tail risk
if not (
    d.shape == (12,) and np.all(np.isfinite(d))
    and math.isfinite(goal)
    and math.isfinite(alpha)
    and len(d)==12 and np.std(d)>0 and 0<alpha<.5
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Average candidate minus baseline across the fresh feed lots.
mean = np.mean(d)

# Estimate between-pair variability using n minus one degrees of freedom.
s = np.std(d,ddof=1)

# Divide sample SD by the square root of the number of independent pairs.
se = s/math.sqrt(len(d))

# Use the upper 95th percentile with 11 degrees of freedom.
tcrit = stats.t.ppf(1-alpha,len(d)-1)

# Subtract the one-sided margin from the observed mean.
lower = mean-tcrit*se

# Compare the sample mean with the worthwhile gain in SE units.
stat = (mean-goal)/se

# Compute the probability of a statistic at least this large at the null boundary.
p = stats.t.sf(stat,len(d)-1)

# Require the lower bound to exceed the fixed threshold strictly.
decision = "Clear" if lower>goal else "Hold"

# Reconcile with the corresponding Excel sheet.
print("Mean difference =", mean if isinstance(mean, str) else f"{mean:.2f}")
print("Sample SD =", s if isinstance(s, str) else f"{s:.3f}")
print("Standard error =", se if isinstance(se, str) else f"{se:.3f}")
print("One-sided t multiplier =", tcrit if isinstance(tcrit, str) else f"{tcrit:.3f}")
print("Lower bound =", lower if isinstance(lower, str) else f"{lower:.2f}")
print("Threshold t statistic =", stat if isinstance(stat, str) else f"{stat:.3f}")
print("Upper-tail p-value < 0.001" if p < 0.001 else "Upper-tail p-value > 0.999" if 0.999 < p < 1 else f"Upper-tail p-value = {p:.3f}")
print("Gain criterion =", decision)

# Experiment: Set the margin to zero as a sensitivity calculation. Keep the original margin for the decision.
