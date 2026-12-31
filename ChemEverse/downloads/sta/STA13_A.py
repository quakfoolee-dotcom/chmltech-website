"""ChemEverse STA13_A | Compare three membrane types
Test equality of mean flux across independent membrane groups. Assume approximately normal residuals and common variance.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
a = np.array([22, 24, 23, 23], dtype=float)  # Flux type A (L/(m²·h))
b = np.array([25, 28, 26, 25], dtype=float)  # Flux type B (L/(m²·h))
c = np.array([27, 29, 31, 29], dtype=float)  # Flux type C (L/(m²·h))
if not (
    a.shape == (4,) and np.all(np.isfinite(a))
    and b.shape == (4,) and np.all(np.isfinite(b))
    and c.shape == (4,) and np.all(np.isfinite(c))
    and min(len(a),len(b),len(c))>1 and sum(np.var(g) for g in (a,b,c))>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Sum squared deviations about each group mean.
sse = sum(np.sum((g-g.mean())**2) for g in (a,b,c))

# Three fitted means cost three degrees of freedom.
df = len(a)+len(b)+len(c)-3

# Pool within-group variation under equal error variance.
mse = sse/df

# Measure dispersion around the grand mean.
sst = np.sum((np.r_[a,b,c]-np.mean(np.r_[a,b,c]))**2)

# Remove within-group variation from total variation.
ssg = sst-sse

# Divide the group mean square with two degrees of freedom by the residual mean square.
f = ssg/2/mse

# Use only the upper F tail since large ratios indicate separation.
p = stats.f.sf(f,2,df)

# Reconcile with the corresponding Excel sheet.
print("Within-group SS =", sse if isinstance(sse, str) else f"{sse:.2f}")
print("Within-group degrees of freedom =", df if isinstance(df, str) else f"{df:.0f}")
print("Residual mean square =", mse if isinstance(mse, str) else f"{mse:.3f}")
print("Total SS =", sst if isinstance(sst, str) else f"{sst:.2f}")
print("Between-group SS =", ssg if isinstance(ssg, str) else f"{ssg:.2f}")
print("ANOVA F statistic =", f if isinstance(f, str) else f"{f:.2f}")
print("Upper-tail p-value < 0.001" if p < 0.001 else "Upper-tail p-value > 0.999" if 0.999 < p < 1 else f"Upper-tail p-value = {p:.3f}")

# Experiment: Shift each group to the same mean without changing within-group variability.
