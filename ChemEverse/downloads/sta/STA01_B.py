"""ChemEverse STA01_B | Count independent comparisons
A shift log holds repeated readings on paired runs. What sample size supports a treatment comparison?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
lots = 12  # Fresh independent lots
readings = 10  # Readings per arm
if not (
    math.isfinite(lots)
    and math.isfinite(readings)
    and lots%1==0 and readings%1==0
    and lots>=2 and readings>=1
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Split each lot between two separately reset test cells.
arms = 2*lots

# Multiply runs by observations per arm.
records = arms*readings

# One difference per lot contributes information. Estimating the mean costs one degree of freedom.
df = lots-1

# Reconcile with the corresponding Excel sheet.
print("Reset runs =", arms if isinstance(arms, str) else f"{arms:.0f}")
print("Logged values =", records if isinstance(records, str) else f"{records:.0f}")
print("Paired test degrees of freedom =", df if isinstance(df, str) else f"{df:.0f}")

# Experiment: Increase readings to 60 while keeping lots fixed.
