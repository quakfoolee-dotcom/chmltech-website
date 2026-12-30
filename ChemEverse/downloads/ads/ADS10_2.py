# ADS10 · Numerical modelling and verification of fixed beds
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

velocity = 0.02  # Interstitial velocity (m/s)
dispersion = 5e-05  # Physical axial dispersion (m²/s)
retard = 2  # Equilibrium retardation (1)
cellwidth = 0.02  # Cell width (m)
timestep = 0.1  # Explicit step duration (s)

courant = velocity*timestep/(retard*cellwidth)  # Advective Courant number (1)
diffnumber = dispersion*timestep/(retard*cellwidth**2)  # Diffusion number (1)
margin = 1-courant-2*diffnumber  # Interior weight margin (1)
first = 0.6+courant*(1-0.6)+diffnumber*(0.3-0.6)  # New cell 1 mean (1)
middle = 0.3+courant*(0.6-0.3)+diffnumber*(0.6-2*0.3+0.1)  # New cell 2 mean (1)
last = 0.1+(courant+diffnumber)*(0.3-0.1)  # New cell 3 mean (1)
newinventory = retard*cellwidth*(first+middle+last-1)  # Normalized storage change (m)
fluxinventory = 0.9*velocity*timestep  # Net boundary flux integral (m)
residual = newinventory-fluxinventory  # Conservative residual (m)
numericaldiff = velocity*cellwidth*(1-courant)/2  # Numerical dispersion diagnostic (m²/s)
diffusionratio = numericaldiff/dispersion  # Numerical/physical dispersion indicator (1)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Advective Courant number (dimensionless) = ' + display(courant))
print('Diffusion number (dimensionless) = ' + display(diffnumber))
print('Interior weight margin (dimensionless) = ' + display(margin))
print('New cell 1 mean (dimensionless) = ' + display(first))
print('New cell 2 mean (dimensionless) = ' + display(middle))
print('New cell 3 mean (dimensionless) = ' + display(last))
print('Normalized storage change (m) = ' + display(newinventory))
print('Net boundary flux integral (m) = ' + display(fluxinventory))
print('Conservative residual (m) = ' + display(residual))
print('Numerical dispersion diagnostic (m²/s) = ' + display(numericaldiff))
print('Numerical/physical dispersion indicator (dimensionless) = ' + display(diffusionratio))
