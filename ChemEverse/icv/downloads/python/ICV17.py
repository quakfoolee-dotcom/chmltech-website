# Determine the correction sign
from math import sqrt, pi, exp, log
A = 104.6  # New mean (µm)
B = 3.2  # Mean paired difference (µm)
from math import isfinite
if not all(isfinite(x) for x in (A, B)) or not (A>0):
    raise ValueError("Check input ranges, denominators and count units.")
result = A-B
print(f"{result:,.1f} µm")

# Estimate offset uncertainty
from math import sqrt, pi, exp, log
A = 2.4  # Paired standard deviation (µm)
B = 16  # Pair count (pairs)
C = 0.8  # Common reference uncertainty (µm)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>=0 and B>=2 and C>=0 and B==int(B)):
    raise ValueError("Check input ranges, denominators and count units.")
result = sqrt(A**2/B+C**2)
print(f"{result:,.2f} µm")

# Check an upper specification
from math import sqrt, pi, exp, log
A = 101.4  # Corrected diameter (µm)
B = 1.8  # Repeat standard deviation (µm)
C = 9  # Independent repeats (readings)
D = 1  # Offset uncertainty (µm)
E = 2  # Coverage factor (1)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D, E)) or not (A>0 and B>=0 and C>=1 and D>=0 and E>0 and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = A+E*sqrt(B**2/C+D**2)
print(f"{result:,.1f} µm")

from math import sqrt
for n in (31,32):
    upper = 101.4 + 2*sqrt(1.8**2/n+1)
    print(n, round(upper,4), "µm", upper<=103.5)
