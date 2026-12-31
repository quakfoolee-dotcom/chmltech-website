"""ChemEverse STA20_B | Check auxiliary limits and decide
Take the worst observed candidate values and the gain analysis together. Is there sufficient evidence to advance?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
d = np.array([6, 1, 7, 2, 4, 3, 6, 1, 5, 2, 7, 4], dtype=float)  # Paired gain (L/(m²·h))
r = 98.4  # Worst recovery (%)
s = 1.14  # Highest energy (kWh/m³)
rmin = 98  # Minimum recovery (%)
emax = 1.2  # Energy ceiling (kWh/m³)
goal = 3  # Useful gain
if not (
    d.shape == (12,) and np.all(np.isfinite(d))
    and math.isfinite(r)
    and math.isfinite(s)
    and math.isfinite(rmin)
    and math.isfinite(emax)
    and math.isfinite(goal)
    and len(d)==12 and np.std(d)>0 and 0<=r<=100 and s>=0 and 0<=rmin<=100 and emax>=0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Use a fixed one-sided 95% confidence bound for the mean paired gain.
low = np.mean(d)-stats.t.ppf(.95,len(d)-1)*np.std(d,ddof=1)/math.sqrt(len(d))

# Use the lowest observed recovery across the full confirmation set.
rmargin = r-rmin

# Use the largest measured specific energy.
emargin = emax-s

# Require the flux criterion and both observed-run limits to pass together.
decision = "Advance" if low>goal and rmargin>=0 and emargin>=0 else "Hold"

# Reconcile with the corresponding Excel sheet.
print("Lower gain bound =", low if isinstance(low, str) else f"{low:.2f}")
print("Recovery margin (points) =", rmargin if isinstance(rmargin, str) else f"{rmargin:.2f}")
print("Energy margin (kWh/m³) =", emargin if isinstance(emargin, str) else f"{emargin:.3f}")
print("Recommendation =", decision)

# Experiment: Set the mean gain threshold to 2 as a diagnostic and then change worst recovery to 97.9%. Which rule prevents advancement?
