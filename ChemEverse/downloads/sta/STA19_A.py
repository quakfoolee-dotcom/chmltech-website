"""ChemEverse STA19_A | Screen operating settings before ranking
Three synthetic bids have progressively higher flux. Which satisfies both auxiliary limits and gives the largest qualifying response?
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
flux = np.array([30, 35, 39], dtype=float)  # Flux (L/(m²·h))
rec = np.array([99.2, 98.7, 97.8], dtype=float)  # Recovery (%)
energy = np.array([0.85, 1.1, 1.24], dtype=float)  # Energy (kWh/m³)
rmin = 98  # Minimum recovery (%)
emax = 1.2  # Energy ceiling (kWh/m³)
if not (
    flux.shape == (3,) and np.all(np.isfinite(flux))
    and rec.shape == (3,) and np.all(np.isfinite(rec))
    and energy.shape == (3,) and np.all(np.isfinite(energy))
    and math.isfinite(rmin)
    and math.isfinite(emax)
    and min(flux)>=0 and min(rec)>=0 and max(rec)<=100 and min(energy)>=0 and 0<=rmin<=100 and emax>=0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Retain the flux only when recovery and energy both pass.
q0 = flux[0] if rec[0]>=rmin and energy[0]<=emax else "Excluded"

# Retain the flux only when recovery and energy both pass.
q1 = flux[1] if rec[1]>=rmin and energy[1]<=emax else "Excluded"

# Retain the flux only when recovery and energy both pass.
q2 = flux[2] if rec[2]>=rmin and energy[2]<=emax else "Excluded"

# Compare eligible responses. Report no feasible setting if every candidate fails.
best = max((v for v in (q0,q1,q2) if not isinstance(v,str)),default="None")

# Reconcile with the corresponding Excel sheet.
print("Setting 1 eligible flux =", q0 if isinstance(q0, str) else f"{q0:.2f}")
print("Setting 2 eligible flux =", q1 if isinstance(q1, str) else f"{q1:.2f}")
print("Setting 3 eligible flux =", q2 if isinstance(q2, str) else f"{q2:.2f}")
print("Best eligible flux =", best if isinstance(best, str) else f"{best:.2f}")

# Experiment: Lower the energy ceiling to 0.8. Do any candidates remain?
