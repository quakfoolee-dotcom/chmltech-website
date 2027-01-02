# Distinguish foam from liquid
from math import sqrt, pi, exp, log
A = 112  # Foam top row (px)
B = 148  # Bulk liquid row (px)
C = 0.5  # Scale (mm/px)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (B>=A and C>0):
    raise ValueError("Check input ranges, denominators and count units.")
result = (B-A)*C
print(f"{result:,.1f} mm")

# Fit a settling segment
from math import sqrt, pi, exp, log
A = 300  # First height (mm)
B = 282  # Second height (mm)
C = 261  # Third height (mm)
D = 240  # Fourth height (mm)
E = 2  # Time step (min)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D, E)) or not (E>0):
    raise ValueError("Check input ranges, denominators and count units.")
result = (3*A+B-C-3*D)/(10*E)
print(f"{result:,.2f} mm/min")

# Reconcile the zone inventory
from math import sqrt, pi, exp, log
A = 300  # Initial height (mm)
B = 12  # Initial fraction (%)
C = 180  # Current front height (mm)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>0 and B>=0 and B<=100 and C>0 and A*B<=100*C):
    raise ValueError("Check input ranges, denominators and count units.")
result = A*B/C
print(f"{result:,.1f} %")

volume_ml = 100*(30-40)*0.5/10
print("Swept rate (mL/s)", round(volume_ml/15,2))
