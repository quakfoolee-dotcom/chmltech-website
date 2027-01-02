# Correct a vibrating camera
from math import sqrt, pi, exp, log
A = 248  # Initial row (px)
B = 220  # Final row (px)
C = -3  # Mark displacement (px)
D = 0.08  # Scale (mm/px)
E = 0.025  # Elapsed time (s)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D, E)) or not (D>0 and E>0):
    raise ValueError("Check input ranges, denominators and count units.")
result = -1*(B-A-C)*D/E
print(f"{result:,.1f} mm/s")

# Set a blur budget
from math import sqrt, pi, exp, log
A = 1  # Maximum blur (px)
B = 0.06  # Image scale (mm/px)
C = 120  # Apparent speed (mm/s)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>=0 and B>0 and C>0):
    raise ValueError("Check input ranges, denominators and count units.")
result = 1000*A*B/C
print(f"{result:,.2f} ms")

# Determine slip in upward flow
from math import sqrt, pi, exp, log
A = 186  # Initial row (px)
B = 174  # Final row (px)
C = 0.1  # Scale (mm/px)
D = 0.04  # Time interval (s)
E = 45  # Liquid velocity (mm/s)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D, E)) or not (C>0 and D>0):
    raise ValueError("Check input ranges, denominators and count units.")
result = (A-B)*C/D-E
print(f"{result:,.0f} mm/s")

from math import hypot, sqrt
speed = -0.080*((220-248)-(-3))/0.025
motion_u = 0.080*sqrt(4*0.5**2)/0.025
print("Slip and standard uncertainty (mm/s)", speed-45, round(hypot(motion_u,4),1))
