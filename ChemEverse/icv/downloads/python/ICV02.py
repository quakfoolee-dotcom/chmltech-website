# Convert sensor pitch to a field width
from math import sqrt, pi, exp, log
A = 2048  # Active width (px)
B = 3.45  # Sensor pitch (µm/px)
C = 0.5  # Magnification (1)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>0 and B>0 and C>0 and A==int(A)):
    raise ValueError("Check input ranges, denominators and count units.")
result = A*B/C/1000
print(f"{result:,.1f} mm")

# Challenge the 12 mm design
from math import sqrt, pi, exp, log
A = 30  # Crystal width (µm)
B = 2400  # Columns (px)
C = 12  # Field width (mm)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>0 and B>0 and C>0 and B==int(B)):
    raise ValueError("Check input ranges, denominators and count units.")
result = A*B/(1000*C)
print(f"{result:,.0f} px")

# Explain a false band
from math import sqrt, pi, exp, log
A = 65  # Pattern frequency (cycles/mm)
B = 100  # Sampling rate (samples/mm)
from math import isfinite
if not all(isfinite(x) for x in (A, B)) or not (A>=0 and B>0):
    raise ValueError("Require nonnegative pattern frequency and positive sampling rate.")
result = abs((A + B/2) % B - B/2)
print(f"{result:,.0f} cycles/mm")

from math import ceil
width_um, particle_um, fraction, target = 12000, 30, 0.90, 6
print("Minimum columns", ceil(width_um*target/(fraction*particle_um)))
