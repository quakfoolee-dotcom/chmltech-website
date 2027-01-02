# Predict a pixel reading
from math import sqrt, pi, exp, log
A = 800000  # Photon rate (photons/s)
B = 2.5  # Exposure (ms)
C = 0.6  # Quantum efficiency (electrons/photon)
D = 0.25  # Gain (DN/electron)
E = 32  # Dark offset (DN)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D, E)) or not (A>=0 and B>0 and C>=0 and C<=1 and D>0 and E>=0):
    raise ValueError("Check input ranges, denominators and count units.")
result = A*B/1000*C*D+E
print(f"{result:,.0f} DN")

# Correct an apparent shadow
from math import sqrt, pi, exp, log
A = 410  # Sample (DN)
B = 810  # Clear liquid (DN)
C = 10  # Dark (DN)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (B>C):
    raise ValueError("Check input ranges, denominators and count units.")
result = 100*(1-(A-C)/(B-C))
print(f"{result:,.1f} %")

# Test the lamp-change explanation
from math import sqrt, pi, exp, log
A = 530  # Earlier sample (DN)
B = 1030  # Earlier flat (DN)
C = 630  # Later sample (DN)
D = 1230  # Later flat (DN)
E = 30  # Dark offset (DN)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D, E)) or not (B>E and D>E):
    raise ValueError("Check input ranges, denominators and count units.")
result = 100*((C-E)/(D-E)-(A-E)/(B-E))
print(f"{result:,.1f} pp")

from math import sqrt
before, after = 30, 36
se = sqrt(before + after)
print("Count change in standard errors", round((after-before)/se, 2))
