# WPN08 · Cooling, boiler and heat–water integration
# Synthetic example 1
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

ev = 80  # Evaporation (m³/d)
cycles = 4  # Concentration cycles (1)
drift = 1  # Drift loss (m³/d)
ret = 80  # Accepted condensate (m³/d)
lift = 60  # Return temperature lift (K)

liq = ev/(cycles-1)  # Total tower liquid loss (m³/d)
purge = liq-drift  # Tower blowdown (m³/d)
make = ev+liq  # Tower makeup (m³/d)
boil = 104-ret  # Boiler makeup (m³/d)
fresh = make+boil  # Combined freshwater (m³/d)
heat = 4.18*ret*lift  # Recovered sensible heat (MJ/d)
divert = 100-ret  # Unreturned water (m³/d)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Total tower liquid loss (m³/d) = ' + display(liq))
print('Tower blowdown (m³/d) = ' + display(purge))
print('Tower makeup (m³/d) = ' + display(make))
print('Boiler makeup (m³/d) = ' + display(boil))
print('Combined freshwater (m³/d) = ' + display(fresh))
print('Recovered sensible heat (MJ/d) = ' + display(heat))
print('Unreturned water (m³/d) = ' + display(divert))
