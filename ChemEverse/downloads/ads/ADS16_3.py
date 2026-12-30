# ADS16 · Ion exchange equilibrium and selectivity
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

ca = 1  # Target A (mmol/L)
cb = 25  # Competitor B (mmol/L)
kc = 8  # Conditional selectivity (1)
qs = 2  # Dry exchange capacity (mol charge/kg)
mass = 20  # Dry resin (kg)

ratio = kc*ca/cb  # Competition number (1)
ya = ratio/(1+ratio)  # Target charge fraction (1)
yb = 1-ya  # Competitor charge fraction (1)
qa = qs*ya  # A loading (mol/kg)
na = mass*qa  # Bound A inventory (mol)
slope = qs*kc*cb/(cb+kc*ca)**2  # Differential loading ((mol/kg)/(mmol/L))
elastic = 1-ya  # Elasticity (1)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Competition number (dimensionless) = ' + display(ratio))
print('Target charge fraction (dimensionless) = ' + display(ya))
print('Competitor charge fraction (dimensionless) = ' + display(yb))
print('A loading (mol/kg) = ' + display(qa))
print('Bound A inventory (mol) = ' + display(na))
print('Differential loading ((mol/kg)/(mmol/L)) = ' + display(slope))
print('Elasticity (dimensionless) = ' + display(elastic))
