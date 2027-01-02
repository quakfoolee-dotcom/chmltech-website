# Calculate binary Dice
from math import sqrt, pi, exp, log
A = 840  # Common foreground (pixels)
B = 60  # Extra foreground (pixels)
C = 100  # Missed foreground (pixels)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>=0 and B>=0 and C>=0 and A==int(A) and B==int(B) and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
if A+B+C==0:
    result = None
    print("Undefined")
else:
    result = 2*A/(2*A+B+C)
    print(f"{result:,.3f} ")

# Quantify an unresolved pair
from math import sqrt, pi, exp, log
A = 80  # Diameter of each (µm)
B = 2  # Original particles in the merged label (particles)
from math import isfinite
if not all(isfinite(x) for x in (A, B)) or not (A>0 and B>0 and B==int(B)):
    raise ValueError("Check input ranges, denominators and count units.")
result = A*sqrt(B)
print(f"{result:,.1f} µm")

# Diagnose a biased contour
from math import sqrt, pi, exp, log
A = 1210  # Predicted area (pixels)
B = 1000  # Reference area (pixels)
from math import isfinite
if not all(isfinite(x) for x in (A, B)) or not (A>=0 and B>0):
    raise ValueError("Check input ranges, denominators and count units.")
result = 100*(sqrt(A/B)-1)
print(f"{result:,.1f} %")

from pathlib import Path
import csv
for case in ['reference','challenge']:
    path = Path(__file__).resolve().parent.parent.joinpath('frames/ICV16_'+case+'.csv')
    with path.open() as f:
        pixels = list(csv.DictReader(f))
    # Row-major index sets preserve the geometry of the field.
    truth = {j for j,p in enumerate(pixels) if int(p['reference'])}
    pred = {j for j,p in enumerate(pixels) if int(p['mask'])}
    regions = {int(p['component']) for p in pixels} - {0}
    score = 2*len(truth & pred)/(len(truth)+len(pred))
    print(case, 'Dice', round(score,4), 'objects', len(regions))
    print('Extra', len(pred-truth), 'missed', len(truth-pred))

sizes, found = [1000,10], [1000,0]
pooled = 2*sum(found)/(sum(found)+sum(sizes))
per_field = [2*x/(x+y) for x,y in zip(found,sizes)]
print("Pooled and mean field Dice", round(pooled,3), sum(per_field)/len(sizes))
