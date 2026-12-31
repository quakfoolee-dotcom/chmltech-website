"""ChemEverse STA14_B | Estimate order bias from fouling
Contrast a monotone pressure ramp with an interleaved schedule when flux declines linearly with run order.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
gain = 4  # True high minus low flux
drift = -0.8  # Flux change per run
ramp = np.array([5, 6, 7, 8], dtype=float)  # Ramp order for high trials
mix = np.array([1, 4, 6, 7], dtype=float)  # Mixed order for high trials
if not (
    math.isfinite(gain)
    and math.isfinite(drift)
    and ramp.shape == (4,) and np.all(np.isfinite(ramp))
    and mix.shape == (4,) and np.all(np.isfinite(mix))
    and all(len(order)==4 and len(set(order))==4 and set(order)<=set(range(1,9)) for order in (ramp, mix))
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Four high and four low runs fill positions 1 through 8. Twice the high mean minus nine gives the order gap.
rampgap = 2*np.mean(ramp)-9

# Repeat with the interleaved high positions.
mixgap = 2*np.mean(mix)-9

# Add the systematic order contribution to the true treatment contrast.
apparent = gain+drift*rampgap

# Under linear decline equal mean positions cancel order bias.
balanced = gain+drift*mixgap

# Reconcile with the corresponding Excel sheet.
print("Ramp order gap =", rampgap if isinstance(rampgap, str) else f"{rampgap:.0f}")
print("Mixed order gap =", mixgap if isinstance(mixgap, str) else f"{mixgap:.0f}")
print("Ramp estimate =", apparent if isinstance(apparent, str) else f"{apparent:.2f}")
print("Mixed estimate =", balanced if isinstance(balanced, str) else f"{balanced:.2f}")

# Experiment: Double fouling drift. Keep each schedule as four distinct positions in 1 through 8.
