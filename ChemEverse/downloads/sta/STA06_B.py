"""ChemEverse STA06_B | Check an analyser for bias
An analyser might read high or low. Use a two-sided test of zero mean difference from a certified reference.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
diff = np.array([0.11, 0.24, -0.12, 0.09, 0.06, 0.17, 0.04, 0.12], dtype=float)  # Signed bias (mg/L)
alpha = 0.05  # Combined tail risk
if not (
    diff.shape == (8,) and np.all(np.isfinite(diff))
    and math.isfinite(alpha)
    and 0<alpha<1 and np.std(diff)>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Retain signs when averaging independent reference errors.
bias = np.mean(diff)

# Scale the mean by its estimated standard error under zero bias.
stat = bias*math.sqrt(len(diff))/np.std(diff,ddof=1)

# Add both symmetric tail probabilities under the null.
p = 2*stats.t.sf(abs(stat),len(diff)-1)

# Compare the two-sided p-value with the prespecified alpha.
decision = "Investigate" if p<alpha else "Inconclusive"

# Reconcile with the corresponding Excel sheet.
print("Average bias (mg/L) =", bias if isinstance(bias, str) else f"{bias:.3f}")
print("Signed t =", stat if isinstance(stat, str) else f"{stat:.3f}")
print("Two-sided p-value < 0.001" if p < 0.001 else "Two-sided p-value > 0.999" if 0.999 < p < 1 else f"Two-sided p-value = {p:.3f}")
print("Statistical finding =", decision)

# Experiment: Reverse every sign and compare the p-value.
