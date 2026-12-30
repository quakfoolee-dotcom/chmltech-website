# ADS12 · Vacuum swing adsorption (VSA/VPSA)
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

pv = 0.15  # Evacuation pressure (absolute) (bar)
feed = 300  # Feed per bed-cycle (mol)
yco = 0.15  # Feed CO₂ fraction (1)
mass = 100  # Dry adsorbent mass (kg)
eta = 0.35  # Vacuum electrical performance factor (1)

qa = 2*10*yco/(1+10*yco)  # Feed-state CO₂ loading (mol/kg)
qd = 2*10*0.35*pv/(1+10*0.35*pv)  # Vacuum-state CO₂ loading (mol/kg)
working = 0.65*(qa-qd)  # Usable CO₂ swing (mol/kg)
capture = min(feed*yco,mass*working)  # Recovered CO₂ per cycle (mol)
rec = 100*capture/(feed*yco)  # CO₂ recovery (%)
evac = capture/0.35+0.03*mass  # Total evacuated moles (mol)
cofraction = 100*capture/evac  # Vacuum product CO₂ (%)
vol = evac*8.314462618*298/(100000*pv)  # Equivalent suction gas volume (m³)
work = evac*0.008314462618*298*log(1/pv)/eta  # Vacuum electrical work (kJ)
energy = work/(3600*0.00004401*capture)  # Specific vacuum electricity (kWh/t CO₂)
innert = feed*(1-yco)-(evac-capture)  # N₂ remaining in feed-side exhaust (mol)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Feed-state CO₂ loading (mol/kg) = ' + display(qa))
print('Vacuum-state CO₂ loading (mol/kg) = ' + display(qd))
print('Usable CO₂ swing (mol/kg) = ' + display(working))
print('Recovered CO₂ per cycle (mol) = ' + display(capture))
print('CO₂ recovery (%) = ' + display(rec))
print('Total evacuated moles (mol) = ' + display(evac))
print('Vacuum product CO₂ (%) = ' + display(cofraction))
print('Equivalent suction gas volume (m³) = ' + display(vol))
print('Vacuum electrical work (kJ) = ' + display(work))
print('Specific vacuum electricity (kWh/t CO₂) = ' + display(energy))
print('N₂ remaining in feed-side exhaust (mol) = ' + display(innert))
