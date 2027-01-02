# Filter a crystal edge
from math import sqrt, pi, exp, log
A = 180  # Left pixel (DN)
B = 100  # Centre pixel (DN)
C = 60  # Right pixel (DN)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = (A+2*B+C)/4
print(f"{result:,.0f} DN")

# Estimate residual noise
from math import sqrt, pi, exp, log
A = 8.0  # Input noise (DN)
B = 0.25  # Left weight (1)
C = 0.5  # Centre weight (1)
D = 0.25  # Right weight (1)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D)) or not (A>=0):
    raise ValueError("Check input ranges, denominators and count units.")
result = A*sqrt(B**2+C**2+D**2)
print(f"{result:,.2f} DN")

# Find the minimum dark coverage
from math import sqrt, pi, exp, log
A = 210  # Liquid intensity (DN)
B = 30  # Crystal intensity (DN)
C = 96  # Dark cutoff (DN)
D = 5  # Window size (px)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D)) or not (A>B and A>=C and C>=B and D>0 and D==int(D)):
    raise ValueError("Check input ranges, denominators and count units.")
result = D*(A-C)/(A-B)
print(f"{result:,.2f} px")

from pathlib import Path
import csv
for case in ['reference','challenge']:
    path = Path(__file__).resolve().parent.parent.joinpath('frames/ICV06_'+case+'.csv')
    with path.open() as f:
        pixels = list(csv.DictReader(f))
    # Row-major index sets preserve the geometry of the field.
    truth = {j for j,p in enumerate(pixels) if int(p['reference'])}
    pred = {j for j,p in enumerate(pixels) if int(p['mask'])}
    regions = {int(p['component']) for p in pixels} - {0}
    score = 2*len(truth & pred)/(len(truth)+len(pred))
    print(case, 'Dice', round(score,4), 'objects', len(regions))
    print('Extra', len(pred-truth), 'missed', len(truth-pred))

sd = 9
cov = 6 * sd**2 / 9**2
print("Neighbour correlation", round(cov / (sd**2/9),3))
