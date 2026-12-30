# ADS18 · Preparative chromatography and resolution
# Synthetic example 1
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

length = 0.3  # Packed length (m)
vel = 0.8  # Interstitial velocity (mm/s)
k1 = 2  # Retention factor A (1)
alpha = 1.18  # Selectivity B/A (1)
eddy = 0.02  # Eddy term (mm)
massx = 0.05  # Mass transfer term (s)

k2 = alpha*k1  # Retention factor B (1)
h = eddy+0.04/vel+massx*vel  # Plate height (mm)
plates = 1000*length/h  # Theoretical plates (1)
tm = 1000*length/vel  # Void time (s)
tr1 = tm*(1+k1)  # A retention time (s)
tr2 = tm*(1+k2)  # B retention time (s)
w1 = 4*tr1/sqrt(plates)  # A baseline width (s)
w2 = 4*tr2/sqrt(plates)  # B baseline width (s)
resolution = 2*(tr2-tr1)/(w1+w2)  # Peak resolution (1)
uopt = sqrt(0.04/massx)  # Minimum-H velocity (mm/s)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Retention factor B (dimensionless) = ' + display(k2))
print('Plate height (mm) = ' + display(h))
print('Theoretical plates (dimensionless) = ' + display(plates))
print('Void time (s) = ' + display(tm))
print('A retention time (s) = ' + display(tr1))
print('B retention time (s) = ' + display(tr2))
print('A baseline width (s) = ' + display(w1))
print('B baseline width (s) = ' + display(w2))
print('Peak resolution (dimensionless) = ' + display(resolution))
print('Minimum-H velocity (mm/s) = ' + display(uopt))
