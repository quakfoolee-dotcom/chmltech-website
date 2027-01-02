# Count erosion centres
from math import sqrt, pi, exp, log
A = 12  # Width (px)
B = 8  # Height (px)
C = 5  # Probe width (px)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>0 and B>0 and C>0 and A==int(A) and B==int(B) and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = max(0,A-C+1)*max(0,B-C+1)
print(f"{result:,.0f} pixels")

# Audit component accounting
from math import sqrt, pi, exp, log
A = 18  # Isolated survivors (grains)
B = 4  # Bridged pairs (pairs)
C = 3  # Removed singles (grains)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>=0 and B>=0 and C>=0 and A==int(A) and B==int(B) and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = (A+2*B)-(A+B+C)
print(f"{result:,.0f} ")

# Detect lost watershed pixels
from math import sqrt, pi, exp, log
A = 2400  # Original cluster (pixels)
B = 1080  # First label (pixels)
C = 1272  # Second label (pixels)
D = 1.5  # Image scale (µm/px)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D)) or not (A>=0 and B>=0 and C>=0 and A>=B+C and D>0 and A==int(A) and B==int(B) and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = (A-B-C)*D**2
print(f"{result:,.0f} µm²")

from pathlib import Path
import csv
for case in ['reference','challenge']:
    path = Path(__file__).resolve().parent.parent.joinpath('frames/ICV08_'+case+'.csv')
    with path.open() as f:
        pixels = list(csv.DictReader(f))
    # Row-major index sets preserve the geometry of the field.
    truth = {j for j,p in enumerate(pixels) if int(p['reference'])}
    pred = {j for j,p in enumerate(pixels) if int(p['mask'])}
    regions = {int(p['component']) for p in pixels} - {0}
    score = 2*len(truth & pred)/(len(truth)+len(pred))
    print(case, 'Dice', round(score,4), 'objects', len(regions))
    print('Extra', len(pred-truth), 'missed', len(truth-pred))

heights = [8,4,4]
survivors = [h for h in heights if min(h,12)>=5]
print("Area and count retained (%)", 100*sum(survivors)/sum(heights), round(100*len(survivors)/len(heights),1))
