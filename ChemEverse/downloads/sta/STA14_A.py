"""ChemEverse STA14_A | Use each feed lot as a block
Two settings were tested in random order within each lot. How much variation disappears after accounting for the shared lot?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
low = np.array([21, 27, 24, 30], dtype=float)  # Low setting flux
high = np.array([24, 31, 26, 33], dtype=float)  # High setting flux
if not (
    low.shape == (4,) and np.all(np.isfinite(low))
    and high.shape == (4,) and np.all(np.isfinite(high))
    and len(high)==len(low) and np.std(high-low)>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Compare settings within each lot and then average.
gain = np.mean(high-low)

# Pool the two equal-sized within-treatment variances without accounting for blocks.
raw = (np.var(low,ddof=1)+np.var(high,ddof=1))/2

# Differences remove additive lot effects. Their sample variance equals twice the two-treatment blocked residual mean square.
blocked = np.var(high-low,ddof=1)/2

# Compare error scales under the two analyses.
ratio = raw/blocked

# Reconcile with the corresponding Excel sheet.
print("Setting gain (L/(m²·h)) =", gain if isinstance(gain, str) else f"{gain:.2f}")
print("Unblocked MSE =", raw if isinstance(raw, str) else f"{raw:.3f}")
print("Blocked MSE =", blocked if isinstance(blocked, str) else f"{blocked:.3f}")
print("Unblocked / blocked MSE =", ratio if isinstance(ratio, str) else f"{ratio:.0f}")

# Experiment: Move one high reading to the wrong lot and inspect the error ratio.
