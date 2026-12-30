# ADS01 · Thermodynamics of adsorption
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

p = 3  # Adsorption pressure (bar)
temp = 360  # Temperature (K)
heat = 25  # Heat magnitude (kJ/mol)
bref = 0.8  # Reference affinity (bar⁻¹)
qs = 5  # Saturation capacity (mol/kg)
vol = 0.4  # Assigned adsorbed volume (cm³/g)

b = bref*exp(heat*1000/8.314462618*(1/temp-1/298.15))  # Affinity (bar⁻¹)
z = b*p  # Fugacity parameter (1)
theta = z/(1+z)  # Fraction occupied (1)
qabs = qs*theta  # Absolute loading (mol/kg)
cgas = p*100000/(8.314462618*temp)  # Free-gas concentration (mol/m³)
nref = vol*0.001*cgas  # Reference inventory (mol/kg)
qexc = qabs-nref  # Excess loading (mol/kg)
pct = 100*nref/qabs  # Excess correction fraction (%)
qlow = qs*b*0.10/(1+b*0.10)  # Low-pressure absolute loading (mol/kg)
working = qabs-qlow  # Equilibrium working capacity (mol/kg)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Affinity (bar⁻¹) = ' + display(b))
print('Fugacity parameter (dimensionless) = ' + display(z))
print('Fraction occupied (dimensionless) = ' + display(theta))
print('Absolute loading (mol/kg) = ' + display(qabs))
print('Free-gas concentration (mol/m³) = ' + display(cgas))
print('Reference inventory (mol/kg) = ' + display(nref))
print('Excess loading (mol/kg) = ' + display(qexc))
print('Excess correction fraction (%) = ' + display(pct))
print('Low-pressure absolute loading (mol/kg) = ' + display(qlow))
print('Equilibrium working capacity (mol/kg) = ' + display(working))
