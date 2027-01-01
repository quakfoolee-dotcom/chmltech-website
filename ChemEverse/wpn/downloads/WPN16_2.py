# WPN16 · Crystallization and terminal residuals
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

load = 12  # Trace input (kg/d)
ship = 2000  # Planned dry shipment (kg/d)
grade = 0.003  # Impurity mass limit (1)
carry = 0.12  # Retained liquor (m³/d)
chem = 30  # Liquor concentration ceiling (kg/m³)

allow = ship*grade  # Allowed impurity (kg/d)
limit = allow/carry  # Grade-based liquor ceiling (kg/m³)
bound = min(limit,chem)  # Binding concentration ceiling (kg/m³)
purge = max(0,load/bound-carry)  # Minimum terminal feed (m³/d)
conc = load/(carry+purge)  # Steady liquor concentration (kg/m³)
cake = conc*carry  # Tracer on dry product (kg/d)
waste = purge*conc  # Tracer in mixed residue (kg/d)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Allowed impurity (kg/d) = ' + display(allow))
print('Grade-based liquor ceiling (kg/m³) = ' + display(limit))
print('Binding concentration ceiling (kg/m³) = ' + display(bound))
print('Minimum terminal feed (m³/d) = ' + display(purge))
print('Steady liquor concentration (kg/m³) = ' + display(conc))
print('Tracer on dry product (kg/d) = ' + display(cake))
print('Tracer in mixed residue (kg/d) = ' + display(waste))
