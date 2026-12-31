"""ChemEverse STA17_B | Determine what the design can estimate
Can an intercept, two slopes, an interaction and two squared effects be estimated separately? Compare a centred corner design with an expanded grid.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
corn = 4  # Corner settings
centre = 1  # Centre settings
edges = 4  # Edge midpoints
lots = 3  # Independent complete lots
if not (
    math.isfinite(corn)
    and math.isfinite(centre)
    and math.isfinite(edges)
    and math.isfinite(lots)
    and lots%1==0
    and corn==4 and centre==1 and edges==4 and lots>=1
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Four independent corner patterns and a centre supply five independent rows. The two squared columns are identical.
rank1 = np.linalg.matrix_rank([[1,x,z,x*z,x*x,z*z] for x,z in [(-1,-1),(-1,1),(1,-1),(1,1),(0,0)]])

# The four specified face midpoints separate the squared columns and supply one missing degree of freedom in this six-term model.
rank2 = np.linalg.matrix_rank([[1,x,z,x*z,x*x,z*z] for x in [-1,0,1] for z in [-1,0,1]])

# Repeat each distinct setting once per independent lot.
runs = (corn+centre+edges)*lots

# Count the intercept only once. Each additional lot requires a block contrast.
df = runs-rank2-(lots-1)

# Reconcile with the corresponding Excel sheet.
print("Original model rank =", rank1 if isinstance(rank1, str) else f"{rank1:.0f}")
print("Expanded model rank =", rank2 if isinstance(rank2, str) else f"{rank2:.0f}")
print("New design runs =", runs if isinstance(runs, str) else f"{runs:.0f}")
print("Residual degrees of freedom =", df if isinstance(df, str) else f"{df:.0f}")

# Experiment: Change the number of complete lots. Keep the geometry fixed.
