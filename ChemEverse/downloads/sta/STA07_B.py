"""ChemEverse STA07_B | Compare independent lines with unequal variance
Two lines process independently sampled lots. Estimate line B minus line A and a conservative two-sided Welch interval.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
a = np.array([41, 43, 42, 44, 40], dtype=float)  # Line A output (kg/h)
b = np.array([45, 53, 50, 46, 51, 43], dtype=float)  # Line B output (kg/h)
alpha = 0.05  # Combined tail risk
if not (
    a.shape == (5,) and np.all(np.isfinite(a))
    and b.shape == (6,) and np.all(np.isfinite(b))
    and math.isfinite(alpha)
    and 0<alpha<1 and np.var(a)+np.var(b)>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Keep the declared direction B minus A.
delta = np.mean(b)-np.mean(a)

# Divide the first sample variance by its own size.
va = np.var(a,ddof=1)/len(a)

# Use the second variance without pooling.
vb = np.var(b,ddof=1)/len(b)

# Divide squared total variance by the two sampling contributions.
df = (va+vb)**2/(va**2/(len(a)-1)+vb**2/(len(b)-1))

# Round Welch degrees of freedom down for a conservative t multiplier compatible with Excel.
half = stats.t.ppf(1-alpha/2,math.floor(df))*math.sqrt(va+vb)

# Subtract the margin from B minus A.
low = delta-half

# Add the same margin.
high = delta+half

# Reconcile with the corresponding Excel sheet.
print("B minus A (kg/h) =", delta if isinstance(delta, str) else f"{delta:.2f}")
print("Variance of mean A =", va if isinstance(va, str) else f"{va:.3f}")
print("Variance of mean B =", vb if isinstance(vb, str) else f"{vb:.3f}")
print("Welch degrees of freedom =", df if isinstance(df, str) else f"{df:.2f}")
print("Conservative margin (kg/h) =", half if isinstance(half, str) else f"{half:.2f}")
print("Lower difference (kg/h) =", low if isinstance(low, str) else f"{low:.2f}")
print("Upper difference (kg/h) =", high if isinstance(high, str) else f"{high:.2f}")

# Experiment: Double deviations within B while retaining its mean.
