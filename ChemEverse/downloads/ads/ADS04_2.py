# ADS04 · Adsorbent structure, physisorption and pore characterization
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

x = 0.12  # Relative pressure p/p₀ (1)
vm = 200  # Monolayer-equivalent uptake (cm³(STP)/g)
cbet = 130  # BET constant (1)
vp = 0.65  # Pore volume (cm³/g)
rhos = 2.1  # Skeletal density (g/cm³)

uptake = vm*cbet*x/((1-x)*(1+(cbet-1)*x))  # Synthetic BET uptake (cm³(STP)/g)
ordinate = x/(uptake*(1-x))  # Linear BET ordinate (g/cm³(STP))
intercept = 1/(vm*cbet)  # Ideal BET intercept (g/cm³(STP))
slope = (cbet-1)/(vm*cbet)  # Ideal BET slope (g/cm³(STP))
area = vm*6.02214076e23*0.162e-18/22414  # Nominal BET area (m²/g)
xm = 1/(1+sqrt(cbet))  # Relative pressure at monolayer (1)
deq = 4000*vp/area  # Cylindrical-equivalent diameter (nm)
rhoenv = 1/(1/rhos+vp)  # Envelope-density estimate (g/cm³)
eps = vp/(1/rhos+vp)  # Estimated particle pore fraction (1)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Synthetic BET uptake (cm³(STP)/g) = ' + display(uptake))
print('Linear BET ordinate (g/cm³(STP)) = ' + display(ordinate))
print('Ideal BET intercept (g/cm³(STP)) = ' + display(intercept))
print('Ideal BET slope (g/cm³(STP)) = ' + display(slope))
print('Nominal BET area (m²/g) = ' + display(area))
print('Relative pressure at monolayer (dimensionless) = ' + display(xm))
print('Cylindrical-equivalent diameter (nm) = ' + display(deq))
print('Envelope-density estimate (g/cm³) = ' + display(rhoenv))
print('Estimated particle pore fraction (dimensionless) = ' + display(eps))
