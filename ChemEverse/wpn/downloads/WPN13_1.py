# WPN13 · Staged membranes and recovery limits
# Synthetic example 1
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

feed = 10  # Feed salinity (g/L)
passage = 0.6  # NF passage (1)
recovery = 0.7  # RO recovery (1)
flux = 15  # Tail flux target (L/(m²·h))
transfer = 75  # Film coefficient (L/(m²·h))
perm = 1.5  # Effective permeability (L/(m²·h·bar))

inlet = feed*passage  # RO inlet salinity (g/L)
product = 0.01*inlet  # Permeate salinity (g/L)
water = 80*recovery  # RO permeate flow (m³/d)
bulk = (inlet-recovery*product)/(1-recovery)  # Tail bulk salinity (g/L)
wall = product+(bulk-product)*exp(flux/transfer)  # Tail wall salinity (g/L)
osm = 0.8*(wall-product)  # Osmotic difference (bar)
pressure = 2+osm+flux/perm  # Required inlet pressure (bar)
index = max(pressure/60,wall/40,flux/25,product/0.08)  # Largest constraint ratio (1)
reject = 100-water  # Total reject volume (m³/d)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('RO inlet salinity (g/L) = ' + display(inlet))
print('Permeate salinity (g/L) = ' + display(product))
print('RO permeate flow (m³/d) = ' + display(water))
print('Tail bulk salinity (g/L) = ' + display(bulk))
print('Tail wall salinity (g/L) = ' + display(wall))
print('Osmotic difference (bar) = ' + display(osm))
print('Required inlet pressure (bar) = ' + display(pressure))
print('Largest constraint ratio (dimensionless) = ' + display(index))
print('Total reject volume (m³/d) = ' + display(reject))
