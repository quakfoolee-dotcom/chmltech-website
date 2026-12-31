"""ChemEverse STA05_A | Bracket mean clean-water flux
Estimate the long-run mean from eight independent approximately normal pilot runs using a two-sided 95% interval.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
x = np.array([23, 27, 26, 22, 24, 29, 24, 25], dtype=float)  # Flux (L/(m²·h))
alpha = 0.05  # Combined tail probability
if not (
    x.shape == (8,) and np.all(np.isfinite(x))
    and math.isfinite(alpha)
    and 0<alpha<1 and len(x)>1 and np.std(x)>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Average the eight independent fluxes.
mean = np.mean(x)

# Use sample SD because population variability is unknown.
se = np.std(x,ddof=1)/math.sqrt(len(x))

# Allow half of alpha in each tail with n minus one degrees of freedom.
critical = stats.t.ppf(1-alpha/2,len(x)-1)

# Subtract the two-sided margin from the estimate.
low = mean-critical*se

# Add the same margin to the estimate.
high = mean+critical*se

# Reconcile with the corresponding Excel sheet.
print("Mean flux =", mean if isinstance(mean, str) else f"{mean:.2f}")
print("Estimated SE =", se if isinstance(se, str) else f"{se:.3f}")
print("Two-sided t multiplier =", critical if isinstance(critical, str) else f"{critical:.3f}")
print("Lower bound =", low if isinstance(low, str) else f"{low:.2f}")
print("Upper bound =", high if isinstance(high, str) else f"{high:.2f}")

# Experiment: Change alpha to 0.10 and explain the new width.
