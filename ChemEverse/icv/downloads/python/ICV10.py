# Report the fine share by count
from math import sqrt, pi, exp, log
A = 90  # Fine crystals (particles)
B = 10  # Coarse crystals (particles)
from math import isfinite
if not all(isfinite(x) for x in (A, B)) or not (A>=0 and B>=0 and A+B>0 and A==int(A) and B==int(B)):
    raise ValueError("Check input ranges, denominators and count units.")
result = 100*A/(A+B)
print(f"{result:,.1f} %")

# Change the basis to volume
from math import sqrt, pi, exp, log
A = 90  # Fine count (particles)
B = 20  # Fine diameter (µm)
C = 10  # Coarse count (particles)
D = 60  # Coarse diameter (µm)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D)) or not (A>=0 and B>0 and C>=0 and D>0 and A+C>0 and A==int(A) and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = 100*A*B**3/(A*B**3+C*D**3)
print(f"{result:,.1f} %")

# Find the surface-to-volume mean
from math import sqrt, pi, exp, log
A = 90  # Fine count (particles)
B = 20  # Fine diameter (µm)
C = 10  # Coarse count (particles)
D = 60  # Coarse diameter (µm)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D)) or not (A>=0 and B>0 and C>=0 and D>0 and A+C>0 and A==int(A) and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = (A*B**3+C*D**3)/(A*B**2+C*D**2)
print(f"{result:,.1f} µm")

for diameter_um in (40,60):
    print("Area per volume (m²/m³)",round(6*0.020/(diameter_um*1e-6)))
