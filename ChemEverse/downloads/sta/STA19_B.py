"""ChemEverse STA19_B | Stress-test the candidate
An off-design feed reduces recovery and raises specific energy. Which limit drives the revised choice?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
rec = 98.7  # Nominal recovery (%)
drop = 0.4  # Recovery loss (points)
sec = 1.1  # Energy (kWh/m³)
rise = 0.12  # Fractional energy increase
rmin = 98  # Recovery floor (%)
emax = 1.2  # Energy ceiling (kWh/m³)
if not (
    math.isfinite(rec)
    and math.isfinite(drop)
    and math.isfinite(sec)
    and math.isfinite(rise)
    and math.isfinite(rmin)
    and math.isfinite(emax)
    and 0<=drop<=rec<=100 and sec>=0 and rise>=0 and 0<=rmin<=100 and emax>=0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Subtract the loss in percentage points and the minimum recovery.
head = rec-drop-rmin

# Subtract stressed energy from the upper limit.
margin = emax-sec*(1+rise)

# Each constraint must retain nonnegative headroom in its own units.
decision = "Accept" if min(head,margin)>=0 else "Reconsider"

# Reconcile with the corresponding Excel sheet.
print("Recovery margin (points) =", head if isinstance(head, str) else f"{head:.2f}")
print("Energy margin (kWh/m³) =", margin if isinstance(margin, str) else f"{margin:.3f}")
print("Robustness check =", decision)

# Experiment: Find the largest increase that just satisfies the energy cap.
