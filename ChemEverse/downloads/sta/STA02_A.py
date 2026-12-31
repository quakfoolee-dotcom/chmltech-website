"""ChemEverse STA02_A | Investigate a sensor spike
How strongly does a single high reading affect a summary of filtrate flux?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
x = np.array([23, 24, 25, 26, 24, 23, 25, 24, 54], dtype=float)  # Flux (L/(m²·h))
if not (
    x.shape == (9,) and np.all(np.isfinite(x))
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Weight every reading equally.
mean = np.mean(x)

# Sort and take the middle reading.
med = np.median(x)

# Subtract the inclusive 25th percentile from the 75th.
iqr = np.quantile(x,.75)-np.quantile(x,.25)

# Add 1.5 interquartile ranges to the upper quartile.
fence = np.quantile(x,.75)+1.5*iqr

# Reconcile with the corresponding Excel sheet.
print("Mean flux =", mean if isinstance(mean, str) else f"{mean:.2f}")
print("Median flux =", med if isinstance(med, str) else f"{med:.2f}")
print("Interquartile range =", iqr if isinstance(iqr, str) else f"{iqr:.2f}")
print("Upper investigation fence =", fence if isinstance(fence, str) else f"{fence:.2f}")

# Experiment: Replace the final point with 24 and compare both location estimates.
