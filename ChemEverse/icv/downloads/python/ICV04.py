# Use two coordinates
from math import sqrt, pi, exp, log
A = 1500  # Reference length (µm)
B = 915.4  # Right coordinate (px)
C = 165.4  # Left coordinate (px)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>0 and B>C):
    raise ValueError("Check input ranges, denominators and count units.")
result = A/(B-C)
print(f"{result:,.2f} µm/px")

# Build a scale uncertainty budget
from math import sqrt, pi, exp, log
A = 1000  # Length (µm)
B = 2.0  # Standard uncertainty in length (µm)
C = 500  # Span (px)
D = 1.5  # Standard uncertainty in span (px)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D)) or not (A>0 and B>=0 and C>0 and D>=0):
    raise ValueError("Check input ranges, denominators and count units.")
result = 100*sqrt((B/A)**2+(D/C)**2)
print(f"{result:,.2f} %")

# Test a borderline crystal
from math import sqrt, pi, exp, log
A = 50.5  # Mean span (px)
B = 2.0  # Scale (µm/px)
C = 0.01  # Scale standard uncertainty (µm/px)
D = 0.4  # Single-frame standard deviation (px)
E = 4  # Frames (frames)
F = 2  # Coverage multiplier (1)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D, E, F)) or not (A>0 and B>0 and C>=0 and D>=0 and E>0 and F>0 and E==int(E)):
    raise ValueError("Check input ranges, denominators and count units.")
result = A*B-F*sqrt((A*C)**2+(B*D)**2/E)
print(f"{result:,.1f} µm")

from math import ceil
for target in (0.40, 0.30):
    budget = target**2 - 0.130
    print(target, "µm", ceil(0.640/budget) if budget > 0 else "Recalibrate")
