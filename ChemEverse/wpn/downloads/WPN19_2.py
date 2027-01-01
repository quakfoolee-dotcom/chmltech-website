# WPN19 · Cost, emissions and uncertainty
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

capital = 2000000  # Incremental capital (CAD)
rate = 0.08  # Annual real rate (1)
flow = 200  # Discharge avoided (m³/d)
energy = 20  # Electricity intensity (kWh/m³)
tariff = 0.15  # Electricity price (CAD/kWh)
other = 1.5  # Other net variable cost (CAD/m³)
grid = 0.3  # Electricity factor (kg CO₂e/kWh)
corr = 0.7  # Energy and price correlation (1)

annual = flow*330  # Annual volume (m³/y)
annuity = capital*rate/(1-(1+rate)**(-15))  # Annual capital payment (CAD/y)
bill = annual*energy*tariff  # Annual electricity bill (CAD/y)
total = annuity+bill+annual*other  # Annual cost before avoided fee (CAD/y)
breakfee = total/annual  # Break-even avoided fee (CAD/m³)
emissions = annual*energy*grid  # Incremental grid emissions (kg CO₂e/y)
uncert = energy*tariff*sqrt(0.1**2+0.2**2+2*corr*0.1*0.2)  # Standard uncertainty in fee (CAD/m³)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Annual volume (m³/y) = ' + display(annual))
print('Annual capital payment (CAD/y) = ' + display(annuity))
print('Annual electricity bill (CAD/y) = ' + display(bill))
print('Annual cost before avoided fee (CAD/y) = ' + display(total))
print('Break-even avoided fee (CAD/m³) = ' + display(breakfee))
print('Incremental grid emissions (kg CO₂e/y) = ' + display(emissions))
print('Standard uncertainty in fee (CAD/m³) = ' + display(uncert))
