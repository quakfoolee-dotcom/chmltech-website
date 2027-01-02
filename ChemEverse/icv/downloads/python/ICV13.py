# Reserve whole batches
from math import sqrt, pi, exp, log
A = 12  # Recorded batches (batches)
B = 2  # Reserved batches (batches)
C = 150  # Frames per batch (frames)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>0 and B>=0 and B<=A and C>0 and A==int(A) and B==int(B) and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = (A-B)*C
print(f"{result:,.0f} frames")

# Quantify repetition
from math import sqrt, pi, exp, log
A = 10  # Independent batches (batches)
B = 20  # Burst length (frames)
C = 0.6  # Within-batch correlation (1)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>0 and B>0 and C>=0 and C<=1 and A==int(A) and B==int(B)):
    raise ValueError("Check input ranges, denominators and count units.")
result = (A*B)/(1+(B-1)*C)
print(f"{result:,.1f} frames")

# Give short batches a voice
from math import sqrt, pi, exp, log
A = 81  # Correct in first batch (frames)
B = 90  # First batch size (frames)
C = 5  # Correct in second batch (frames)
D = 10  # Second batch size (frames)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D)) or not (A>=0 and A<=B and B>0 and C>=0 and C<=D and D>0 and A==int(A) and B==int(B) and C==int(C) and D==int(D)):
    raise ValueError("Check input ranges, denominators and count units.")
result = 100*(A/B+C/D)/2
print(f"{result:,.1f} %")

for frames in (20,10):
    print(200//frames, "batches, effective count", round(200/(1+(frames-1)*0.60),2))
