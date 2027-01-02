# Check a proposed match
from math import sqrt, pi, exp, log
A = 240  # Predicted area (px²)
B = 300  # Reference area (px²)
C = 12  # Shared width (px)
D = 15  # Shared height (px)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D)) or not (A>0 and B>0 and C>=0 and D>=0 and C*D<=A and C*D<=B):
    raise ValueError("Check input ranges, denominators and count units.")
result = C*D/(A+B-C*D)
print(f"{result:,.3f} ")

# Set a displacement budget
from math import sqrt, pi, exp, log
A = 30  # Box width (px)
B = 0.6  # Minimum IoU (1)
from math import isfinite
if not all(isfinite(x) for x in (A, B)) or not (A>0 and B>0 and B<=1):
    raise ValueError("Check input ranges, denominators and count units.")
result = A*(1-B)/(1+B)
print(f"{result:,.1f} px")

# Score crowded fields
from math import sqrt, pi, exp, log
A = 40  # Reference objects (objects)
B = 44  # Retained predictions (boxes)
C = 8  # Unmatched predictions (boxes)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>=0 and B>=0 and C>=0 and C<=B and B-C<=A and A==int(A) and B==int(B) and C==int(C)):
    raise ValueError("Use whole counts. Matches cannot exceed references or predictions.")
if A==0:
    result = None
    print("Undefined")
else:
    result = 100*(B-C)/A
    print(f"{result:,.1f} %")

def overlap(left, other):
    shared = max(0,20-abs(left-other))
    return shared/(40-shared)
for left in (4,0):
    print("IoU by reference", [round(overlap(left,ref),3) for ref in (0,10)])
