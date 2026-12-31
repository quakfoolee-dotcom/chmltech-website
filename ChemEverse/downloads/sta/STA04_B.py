"""ChemEverse STA04_B | Account for within-run correlation
Ten readings share each run. How much does treating all observations as independent understate uncertainty?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
n = 12  # Independent runs
m = 10  # Readings per run
rho = 0.6  # Pairwise correlation
sd = 2  # Reading SD (°C)
if not (
    math.isfinite(n)
    and math.isfinite(m)
    and math.isfinite(rho)
    and math.isfinite(sd)
    and n%1==0 and m%1==0
    and n>0 and m>0 and 0<=rho<=1 and sd>=0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Add covariance from the other readings in each equal-sized cluster.
de = 1+(m-1)*rho

# Treat each reading as independent for the benchmark.
naive = sd/math.sqrt(n*m)

# Inflate variance by the design effect before taking the square root.
true = naive*math.sqrt(de)

# Reconcile with the corresponding Excel sheet.
print("Design effect =", de if isinstance(de, str) else f"{de:.1f}")
print("Naive SE (°C) =", naive if isinstance(naive, str) else f"{naive:.3f}")
print("Adjusted SE (°C) =", true if isinstance(true, str) else f"{true:.3f}")

# Experiment: Set correlation to zero and compare both estimates.
