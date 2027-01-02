# Choose the denominator
from math import sqrt, pi, exp, log
A = 25000  # Frame size (pixels)
B = 5000  # Excluded gasket (pixels)
C = 3400  # Selected inside window (pixels)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>B and B>=0 and C>=0 and C<=A-B and A==int(A) and B==int(B) and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = 100*C/(A-B)
print(f"{result:,.1f} %")

# Move the cut by two levels
from math import sqrt, pi, exp, log
A = 16000  # Valid region (pixels)
B = 180  # Level 91 (pixels)
C = 220  # Level 92 (pixels)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>0 and B>=0 and C>=0 and B+C<=A and A==int(A) and B==int(B) and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = 100*(B+C)/A
print(f"{result:,.2f} percentage points")

# Compare two intensity splits
from math import sqrt, pi, exp, log
A = 20  # Dark level one (counts)
B = 40  # Dark level two (counts)
C = 140  # Bright level one (counts)
D = 160  # Bright level two (counts)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D)) or not (A<=B and B<C and C<=D):
    raise ValueError("Check input ranges, denominators and count units.")
result = 0.25*((C+D)/2-(A+B)/2)**2
print(f"{result:,.0f} counts²")

from pathlib import Path
import csv
for case in ['reference','challenge']:
    path = Path(__file__).resolve().parent.parent.joinpath('frames/ICV07_'+case+'.csv')
    with path.open() as f:
        pixels = list(csv.DictReader(f))
    # Row-major index sets preserve the geometry of the field.
    truth = {j for j,p in enumerate(pixels) if int(p['reference'])}
    pred = {j for j,p in enumerate(pixels) if int(p['mask'])}
    regions = {int(p['component']) for p in pixels} - {0}
    score = 2*len(truth & pred)/(len(truth)+len(pred))
    print(case, 'Dice', round(score,4), 'objects', len(regions))
    print('Extra', len(pred-truth), 'missed', len(truth-pred))

for lamp, low, high in [(100,25.40,27.88),(65,47.76,98.72)]:
    print(lamp, "percent lamp, approximate change in points", round(high-low,2))
