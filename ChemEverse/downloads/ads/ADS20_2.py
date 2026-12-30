# ADS20 · Capstone · Integrated adsorption and ion exchange process design
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

flow = 8  # Feed throughput (m³/h)
cf = 3  # Free target concentration (mmol/L)
eta = 0.95  # Mean capture fraction (1)
service = 12  # Required duty interval (h)
qfit = 0.65  # Pilot working capacity (mol/kg)
derate = 0.65  # Design capacity fraction (1)

capture = flow*cf*eta  # Capture rate (mol/h)
load = capture*service  # Target per service (mol)
qdesign = qfit*derate  # Design capacity (mol/kg)
media = load/qdesign  # Required dry media (kg)
volume = media/650  # Wet packed bed volume (m³)
gross = flow*service  # Gross water per duty (m³)
rinse = 4*volume  # Diverted rinse water (m³)
net = gross-rinse  # Net water (m³)
recovery = net/gross  # Net water recovery (1)
cost = 2*media*14  # Media cost (two beds) (CAD)
holdout = 10*qfit/(1*3*0.95)  # Holdout endpoint forecast (h)
residual = 100*(holdout-2.5)/2.5  # Holdout time error (%)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Capture rate (mol/h) = ' + display(capture))
print('Target per service (mol) = ' + display(load))
print('Design capacity (mol/kg) = ' + display(qdesign))
print('Required dry media (kg) = ' + display(media))
print('Wet packed bed volume (m³) = ' + display(volume))
print('Gross water per duty (m³) = ' + display(gross))
print('Diverted rinse water (m³) = ' + display(rinse))
print('Net water (m³) = ' + display(net))
print('Net water recovery (dimensionless) = ' + display(recovery))
print('Media cost (two beds) (CAD) = ' + display(cost))
print('Holdout endpoint forecast (h) = ' + display(holdout))
print('Holdout time error (%) = ' + display(residual))
