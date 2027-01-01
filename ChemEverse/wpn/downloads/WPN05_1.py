# WPN05 · Segregation and retrofit connections
# Synthetic example 1
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

avail = 80  # Permitted transfer (m³/d)
cap = 100  # Pipe capacity (m³/d)
days = 300  # Matched operating days (d/y)
price = 2  # Net avoided cost (CAD/m³)
fixed = 40000  # Annual connection charge (CAD/y)

rate = min(avail,cap)  # Flow if built (m³/d)
vol = rate*days  # Annual reuse if built (m³/y)
benefit = vol*price  # Annual variable benefit (CAD/y)
margin = benefit-fixed  # Net result if built (CAD/y)
saving = max(0,margin)  # Optimal annual saving (CAD/y)
frac = rate/cap  # Fraction needed for transfer (1)
relax = max(0,benefit-fixed*frac)  # Relaxed optimum (CAD/y)
gap = relax-saving  # Relaxation overstatement (CAD/y)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Flow if built (m³/d) = ' + display(rate))
print('Annual reuse if built (m³/y) = ' + display(vol))
print('Annual variable benefit (CAD/y) = ' + display(benefit))
print('Net result if built (CAD/y) = ' + display(margin))
print('Optimal annual saving (CAD/y) = ' + display(saving))
print('Fraction needed for transfer (dimensionless) = ' + display(frac))
print('Relaxed optimum (CAD/y) = ' + display(relax))
print('Relaxation overstatement (CAD/y) = ' + display(gap))
