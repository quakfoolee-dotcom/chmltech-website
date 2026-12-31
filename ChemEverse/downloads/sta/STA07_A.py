"""ChemEverse STA07_A | Preserve split-lot pairing
Each independent feed lot was split between reference and candidate membranes. Estimate the mean paired gain.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
ref = np.array([18, 25, 27, 19, 36, 21], dtype=float)  # Reference flux (L/(m²·h))
new = np.array([20, 29, 30, 21, 41, 23], dtype=float)  # Candidate flux (L/(m²·h))
alpha = 0.05  # Combined tail risk
if not (
    ref.shape == (6,) and np.all(np.isfinite(ref))
    and new.shape == (6,) and np.all(np.isfinite(new))
    and math.isfinite(alpha)
    and len(ref)==len(new)==6 and 0<alpha<1 and np.std(new-ref)>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Subtract the reference value from its own matched candidate.
_d0 = new[0]-ref[0]

# Subtract the reference value from its own matched candidate.
_d1 = new[1]-ref[1]

# Subtract the reference value from its own matched candidate.
_d2 = new[2]-ref[2]

# Subtract the reference value from its own matched candidate.
_d3 = new[3]-ref[3]

# Subtract the reference value from its own matched candidate.
_d4 = new[4]-ref[4]

# Subtract the reference value from its own matched candidate.
_d5 = new[5]-ref[5]

# Average differences to remove shared lot shifts.
gain = np.mean(new-ref)

# Estimate spread across independent differences.
se = np.std(new-ref,ddof=1)/math.sqrt(len(ref))

# Use the paired degrees of freedom for the two-sided margin.
margin = stats.t.ppf(1-alpha/2,len(ref)-1)*se

# Subtract the margin from the mean paired gain.
low = gain-margin

# Add the margin to the mean paired gain.
high = gain+margin

# Reconcile with the corresponding Excel sheet.
print("Mean gain =", gain if isinstance(gain, str) else f"{gain:.2f}")
print("Paired SE =", se if isinstance(se, str) else f"{se:.3f}")
print("95% margin =", margin if isinstance(margin, str) else f"{margin:.2f}")
print("Lower gain =", low if isinstance(low, str) else f"{low:.2f}")
print("Upper gain =", high if isinstance(high, str) else f"{high:.2f}")

# Experiment: Add 5 to both measurements for the first lot.
