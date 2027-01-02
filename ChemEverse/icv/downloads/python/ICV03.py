# Locate the image plane
from math import sqrt, pi, exp, log
A = 50  # Focal length (mm)
B = 250  # Object distance (mm)
from math import isfinite
if not all(isfinite(x) for x in (A, B)) or not (A>0 and B>A):
    raise ValueError("Check input ranges, denominators and count units.")
result = A*B/(B-A)
print(f"{result:,.1f} mm")

# Limit the streak
from math import sqrt, pi, exp, log
A = 0.5  # Allowable travel (px)
B = 4.0  # Scale (µm/px)
C = 80  # Speed (mm/s)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>=0 and B>0 and C>0):
    raise ValueError("Check input ranges, denominators and count units.")
result = 1000*A*B/C
print(f"{result:,.0f} µs")

# Recover photons after closing the aperture
from math import sqrt, pi, exp, log
A = 100  # Original exposure (µs)
B = 25  # New exposure (µs)
C = 4  # Original f-number (1)
D = 8  # New f-number (1)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D)) or not (A>0 and B>0 and C>0 and D>0):
    raise ValueError("Check input ranges, denominators and count units.")
result = (A/B)*(D/C)**2
print(f"{result:,.0f} ×")

speed_um_s, scale_um_px = 80000, 4
for delay_us in (25, 100*10):
    print("Displacement in pixels", speed_um_s*delay_us*1e-6/scale_um_px)
