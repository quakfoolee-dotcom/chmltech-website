# ADS19 · Adsorbent degradation, uncertainty and scale-up
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

q0 = 1.5  # Fresh working capacity (mol/kg)
kd = 0.0025  # Capacity decay per cycle (1/cycle)
cy = 500  # Cycles completed (cycles)
mass = 500  # Initial adsorbent mass (kg)
loss = 0.0004  # Mass attrition per cycle (1/cycle)
need = 400  # Required working inventory (mol)

frac = exp(-kd*cy)  # Remaining intrinsic capacity (1)
q = q0*frac  # Working capacity now (mol/kg)
survive = mass*exp(-loss*cy)  # Remaining mass (kg)
working = q*survive  # Available working inventory (mol)
margin = working-need  # Inventory margin (mol)
limit = max(0,log(q0*mass/need)/(kd+loss))  # Fresh-to-threshold cycles (cycles)
left = max(0,floor(limit)-cy)  # Remaining whole cycles (screen) (cycles)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Remaining intrinsic capacity (dimensionless) = ' + display(frac))
print('Working capacity now (mol/kg) = ' + display(q))
print('Remaining mass (kg) = ' + display(survive))
print('Available working inventory (mol) = ' + display(working))
print('Inventory margin (mol) = ' + display(margin))
print('Fresh-to-threshold cycles (cycles) = ' + display(limit))
print('Remaining whole cycles (screen) (cycles) = ' + display(left))
