# Transfer to routine production
from math import sqrt, pi, exp, log
A = 0.005  # Defect prevalence (1)
B = 0.9  # Sensitivity (1)
C = 0.02  # False-positive rate (1)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>=0 and A<=1 and B>=0 and B<=1 and C>=0 and C<=1):
    raise ValueError("Check input ranges, denominators and count units.")
if A*B+(1-A)*C==0:
    result = None
    print("Undefined")
else:
    result = 100*A*B/(A*B+(1-A)*C)
    print(f"{result:,.1f} %")

# Budget inspection time
from math import sqrt, pi, exp, log
A = 4000  # Shift throughput (trays)
B = 0.005  # Prevalence (1)
C = 0.9  # Sensitivity (1)
D = 0.02  # False-positive rate (1)
E = 2  # Mean review duration (min/alert)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D, E)) or not (A>=0 and B>=0 and B<=1 and C>=0 and C<=1 and D>=0 and D<=1 and E>=0 and A==int(A)):
    raise ValueError("Check input ranges, denominators and count units.")
result = A*(B*C+(1-B)*D)*E
print(f"{result:,.1f} min")

# Set a validation target
from math import sqrt, pi, exp, log
A = 0.005  # Prevalence (1)
B = 0.9  # Sensitivity (1)
C = 0.5  # Minimum precision (1)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>0 and A<1 and B>0 and B<=1 and C>0 and C<=1):
    raise ValueError("Check input ranges, denominators and count units.")
result = min(100, 100*A*B*(1-C)/(C*(1-A)))
print(f"{result:,.3f} %")

from math import ceil, log, log1p
false_rate = min(150/2-18,18)/3980
print("Maximum rate (%)", round(100*false_rate,3), "Zero-alert sample", ceil(log(.05)/log1p(-false_rate)))
