"""ChemEverse STA01_A | Trace a membrane reading
Convert a collection interval to hourly flux. What if the area was logged incorrectly?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
V = 1.20  # Permeate volume (L)
A = 0.10  # Active area (m²)
dt = 30  # Collection time (min)
if not (
    math.isfinite(V)
    and math.isfinite(A)
    and math.isfinite(dt)
    and V>=0 and A>0 and dt>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Divide elapsed minutes by 60.
hours = dt/60

# Divide the collected volume by hours.
rate = V/hours

# Normalize the flow by active area.
flux = rate/A

# Reconcile with the corresponding Excel sheet.
print("Duration (h) =", hours if isinstance(hours, str) else f"{hours:.2f}")
print("Flow (L/h) =", rate if isinstance(rate, str) else f"{rate:.2f}")
print("Flux (L/(m²·h)) =", flux if isinstance(flux, str) else f"{flux:.1f}")

# Experiment: Double A. Which measured quantities stay unchanged?
