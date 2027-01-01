# WPN15 · Evaporation and mechanical vapour recompression
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

feed = 5000  # Feed rate (kg/h)
xin = 0.08  # Feed salt fraction (1)
xout = 0.28  # Brine salt fraction (1)
bcoef = 20  # Elevation coefficient (K)
lift = 10  # Condensing lift (K)
uval = 1.5  # Service coefficient (kW/(m²·K))
eff = 0.5  # Fraction of ideal heating COP (1)

brine = feed*xin/xout  # Liquid concentrate (kg/h)
vap = feed-brine  # Water evaporated (kg/h)
rise = bcoef*xout  # Boiling-point elevation (K)
drive = lift-rise  # Useful approach (K)
duty = vap*2300/3600  # Evaporative duty (kW)
area = duty/(uval*drive)  # Required heater area (m²)
cop = eff*(350+lift)/lift  # Heating COP (1)
power = duty/cop  # Electrical demand (kW)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Liquid concentrate (kg/h) = ' + display(brine))
print('Water evaporated (kg/h) = ' + display(vap))
print('Boiling-point elevation (K) = ' + display(rise))
print('Useful approach (K) = ' + display(drive))
print('Evaporative duty (kW) = ' + display(duty))
print('Required heater area (m²) = ' + display(area))
print('Heating COP (dimensionless) = ' + display(cop))
print('Electrical demand (kW) = ' + display(power))
