# Recover the average intensity
from math import sqrt, pi, exp, log
A = 120  # Dark count (px)
B = 40  # Dark code (DN)
C = 280  # Bright count (px)
D = 180  # Bright code (DN)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D)) or not (A>=0 and C>=0 and A+C>0 and B>=0 and D>=0 and A==int(A) and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = (A*B+C*D)/(A+C)
print(f"{result:,.0f} DN")

# Include the boundary code
from math import sqrt, pi, exp, log
A = 340  # Below 80 (px)
B = 60  # Exactly 80 (px)
C = 2000  # Valid pixels (px)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>=0 and B>=0 and C>0 and A+B<=C and A==int(A) and B==int(B) and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = 100*(A+B)/C
print(f"{result:,.1f} %")

# Choose a channel for inspection
from math import sqrt, pi, exp, log
A = 150  # Green liquid mean (DN)
B = 90  # Green crystal mean (DN)
C = 8  # Liquid standard deviation (DN)
D = 6  # Crystal standard deviation (DN)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D)) or not (C>=0 and D>=0 and C+D>0):
    raise ValueError("Check input ranges, denominators and count units.")
result = abs(A-B)/sqrt(C**2+D**2)
print(f"{result:,.1f} ")

from pathlib import Path
import csv
for case in ['reference','challenge']:
    path = Path(__file__).resolve().parent.parent.joinpath('frames/ICV05_'+case+'.csv')
    with path.open() as f:
        pixels = list(csv.DictReader(f))
    # Row-major index sets preserve the geometry of the field.
    truth = {j for j,p in enumerate(pixels) if int(p['reference'])}
    pred = {j for j,p in enumerate(pixels) if int(p['mask'])}
    regions = {int(p['component']) for p in pixels} - {0}
    score = 2*len(truth & pred)/(len(truth)+len(pred))
    print(case, 'Dice', round(score,4), 'objects', len(regions))
    print('Extra', len(pred-truth), 'missed', len(truth-pred))

from collections import Counter
import csv
from pathlib import Path
levels = Counter(int(row['raw']) for row in csv.DictReader(Path(__file__).resolve().parent.parent.joinpath('frames/ICV05_challenge.csv').open()))
print("At 120 DN", levels[120], "Coverage (%)", round(100*sum(levels[x] for x in range(121))/sum(levels.values()),2))
