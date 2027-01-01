# WPN14 · Brine preconcentration and route selection
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

salt = 45  # Feed salt (g/L)
tariff = 0.25  # Electricity tariff (CAD/kWh)
steam = 0.004  # Delivered heat price (CAD/kWh)
coef = 0.12  # Stack specific work (kWh/kg)
eff = 0.8  # Pump efficiency (1)

brine = 2*salt  # Terminal salinity (g/L)
pressure = 0.8*brine+10  # RO pressure (bar)
edwork = coef*salt+1  # EDR electricity (kWh/m³)
rowork = 2*pressure/(36*eff)  # RO electricity (kWh/m³)
edcost = edwork*tariff  # EDR energy cost (CAD/m³)
rocost = rowork*tariff  # RO energy cost (CAD/m³)
thermal = 180*steam+1.2*tariff  # Thermal energy cost (CAD/m³)
gap = edcost-thermal  # EDR less thermal cost (CAD/m³)
daily = 50*gap  # Daily EDR premium (CAD/d)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Terminal salinity (g/L) = ' + display(brine))
print('RO pressure (bar) = ' + display(pressure))
print('EDR electricity (kWh/m³) = ' + display(edwork))
print('RO electricity (kWh/m³) = ' + display(rowork))
print('EDR energy cost (CAD/m³) = ' + display(edcost))
print('RO energy cost (CAD/m³) = ' + display(rocost))
print('Thermal energy cost (CAD/m³) = ' + display(thermal))
print('EDR less thermal cost (CAD/m³) = ' + display(gap))
print('Daily EDR premium (CAD/d) = ' + display(daily))
