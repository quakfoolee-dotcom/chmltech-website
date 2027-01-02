# Size the local buffer
from math import sqrt, pi, exp, log
A = 12  # Frame rate (frames/s)
B = 45  # Outage (s)
C = 0.8  # Payload (MB/frame)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>0 and B>=0 and C>0):
    raise ValueError("Check input ranges, denominators and count units.")
result = A*B*C
print(f"{result:,.0f} MB")

# Recover the archive
from math import sqrt, pi, exp, log
A = 540  # Backlog (frames)
B = 18  # Capacity (frames/s)
C = 12  # Arrival rate (frames/s)
from math import isfinite
if not all(isfinite(x) and x >= 0 for x in (A, B, C)):
    raise ValueError("Use nonnegative finite backlog and rates.")
result = 0 if A == 0 else (A/(B-C) if B > C else None)
print("No finite clearance" if result is None else f"{result:,.0f} s")

# Apply a freshness limit
from math import sqrt, pi, exp, log
A = 75.4  # Use time (s)
B = 72.6  # Capture time (s)
C = 0.4  # Relative clock bound (s)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (C>=0 and A-B+C>=0):
    raise ValueError("Use a nonnegative clock bound and check timestamp order.")
result = A-B+C
print(f"{result:,.1f} s")

frame_max = 2.3+0.4
material_max = frame_max+15
print("Frame and material pass", frame_max<=3, material_max<=15)
