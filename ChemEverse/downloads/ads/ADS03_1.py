# ADS03 · Multicomponent adsorption and ideal adsorbed solution theory
# Synthetic example 1
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

p = 5  # Total pressure (bar)
ya = 0.2  # Gas mole fraction A (1)
ba = 1.8  # Affinity A (bar⁻¹)
bb = 0.1  # Affinity B (bar⁻¹)
qs = 5  # Shared saturation (mol/kg)

pa = ya*p  # Partial pressure A (bar)
pb = (1-ya)*p  # Partial pressure B (bar)
w = ba*pa+bb*pb  # Combined product (1)
psi = qs*log(1+w)  # Reduced spreading pressure (mol/kg)
qa = qs*ba*pa/(1+w)  # Loading A (mol/kg)
qb = qs*bb*pb/(1+w)  # Loading B (mol/kg)
qtot = qa+qb  # Total loading (mol/kg)
xa = qa/qtot  # Adsorbed fraction A (1)
alpha = (qa/qb)/(ya/(1-ya))  # Equilibrium selectivity (1)
qapure = qs*ba*pa/(1+ba*pa)  # Pure A at same partial pressure (mol/kg)
loss = 100*(qapure-qa)/qapure  # Competition loss fraction (%)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Partial pressure A (bar) = ' + display(pa))
print('Partial pressure B (bar) = ' + display(pb))
print('Combined product (dimensionless) = ' + display(w))
print('Reduced spreading pressure (mol/kg) = ' + display(psi))
print('Loading A (mol/kg) = ' + display(qa))
print('Loading B (mol/kg) = ' + display(qb))
print('Total loading (mol/kg) = ' + display(qtot))
print('Adsorbed fraction A (dimensionless) = ' + display(xa))
print('Equilibrium selectivity (dimensionless) = ' + display(alpha))
print('Pure A at same partial pressure (mol/kg) = ' + display(qapure))
print('Competition loss fraction (%) = ' + display(loss))
