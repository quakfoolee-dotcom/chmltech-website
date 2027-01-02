# Match a silhouette to a disk
from math import sqrt, pi, exp, log
A = 1963  # Foreground count (pixels)
B = 2.0  # Linear scale (µm/px)
from math import isfinite
if not all(isfinite(x) for x in (A, B)) or not (A>0 and B>0 and A==int(A)):
    raise ValueError("Check input ranges, denominators and count units.")
result = 2*B*sqrt(A/pi)
print(f"{result:,.1f} µm")

# Quantify departure from a circle
from math import sqrt, pi, exp, log
A = 10000  # Projected area (µm²)
B = 500  # Contour length (µm)
from math import isfinite
if not all(isfinite(x) for x in (A, B)) or not (A>0 and B>0):
    raise ValueError("Check input ranges, denominators and count units.")
result = 4*pi*A/B**2
print(f"{result:,.3f} ")

# Decide where to improve precision
from math import sqrt, pi, exp, log
A = 100  # Diameter (µm)
B = 1  # Scale uncertainty (%)
C = 4  # Count uncertainty (%)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>0 and B>=0 and C>=0):
    raise ValueError("Check input ranges, denominators and count units.")
result = A*sqrt((B/100)**2+(C/200)**2)
print(f"{result:,.1f} µm")

from pathlib import Path
import csv
for case in ['reference','challenge']:
    path = Path(__file__).resolve().parent.parent.joinpath('frames/ICV09_'+case+'.csv')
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
    from math import pi, sqrt
    areas = Counter(int(p['component']) for p in pixels if int(p['component']))
    largest = max(areas.values(), default=0)
    scale = 2 if case == 'reference' else 3
    print(largest, 'pixels in largest region')
    for s in sorted({scale, 2}):
        print(s, 'µm/px gives', round(2*s*sqrt(largest/pi),2), 'µm')

fine, coarse = [(1-d/1000)**2 for d in (100,300)]
print("Coarse share (%)", round(100*coarse/(fine+coarse),1))
