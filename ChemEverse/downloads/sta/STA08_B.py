"""ChemEverse STA08_B | Verify the confirmation budget with exact t power
Compare 11 and 12 pairs at the prespecified alternative. Python evaluates the noncentral t survival function. Excel integrates the conditional normal probability numerically.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
mu = 5.00  # Alternative gain (L/(m²·h))
goal = 3.00  # Required gain (L/(m²·h))
sd = 2.50  # Paired SD (L/(m²·h))
alpha = 0.05  # Upper-tail risk
target = 0.8  # Target power
cost = 240  # Cost per run (CAD)
n = 12  # Proposed pairs
if not (
    math.isfinite(mu)
    and math.isfinite(goal)
    and math.isfinite(sd)
    and math.isfinite(alpha)
    and math.isfinite(target)
    and math.isfinite(cost)
    and math.isfinite(n)
    and mu>goal and sd>0 and 0<alpha<.5 and .5<target<1 and cost>=0 and 8<=n<=40 and int(n)==n
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Scale the gap between the alternative and threshold.
effect = (mu-goal)/sd

# One fewer pair leaves n minus two degrees of freedom.
t1 = stats.t.ppf(1-alpha,n-2)

# Use the proposed sample size minus one.
t2 = stats.t.ppf(1-alpha,n-1)

# Average the conditional rejection probability over the scaled chi distribution for the smaller study.
prior = stats.nct.sf(t1,n-2,effect*math.sqrt(n-1))

# Integrate at the proposed sample size. The noncentrality is the standardized margin times the square root of n.
power = stats.nct.sf(t2,n-1,effect*math.sqrt(n))

# Bracket the target with two adjacent integer sample sizes.
verdict = "Add pairs" if power<target else ("Try fewer" if prior>=target else "Minimum met")

# Charge for both arms of each proposed pair.
total = 2*n*cost

# Reconcile with the corresponding Excel sheet.
print("Standardized margin =", effect if isinstance(effect, str) else f"{effect:.3f}")
print("Critical t for n minus 1 =", t1 if isinstance(t1, str) else f"{t1:.3f}")
print("Critical t for n =", t2 if isinstance(t2, str) else f"{t2:.3f}")
print("Power with one fewer pair =", prior if isinstance(prior, str) else f"{prior:.1%}")
print("Proposed power =", power if isinstance(power, str) else f"{power:.1%}")
print("Power check =", verdict)
print("Trial cost (CAD) =", total if isinstance(total, str) else f"${total:,.0f}")

# Experiment: Change the SD and search for a sample size whose previous value falls short. Excel quadrature is designed for 8 to 40 pairs.
