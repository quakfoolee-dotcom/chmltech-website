# ADS17 · Ion exchange column sizing and regeneration
# Synthetic example 1
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

vb = 500  # Wet bed volume (L)
qb = 1  # Reference wet-bed capacity (before utilization) (mol charge/L)
util = 0.65  # Endpoint utilization (1)
flow = 3  # Inlet throughput (m³/h)
cf = 3  # Feed A concentration (mmol/L)
off = 3  # Regeneration duration (h)

usable = vb*qb*util  # Usable target inventory (mol)
rate = flow*cf*0.95  # Target capture rate (mol/h)
service = usable/rate  # Service duration (h)
treated = flow*service  # Gross water (m³)
bedvol = 1000*treated/vb  # Treated bed volumes (1)
waste = 4*vb/1000  # Waste/rinse water (m³)
net = treated-waste  # Net treated water (m³)
average = net/(service+off)  # Single-bed net productivity (m³/h)
margin = service-off  # Two-bed nominal margin (h)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Usable target inventory (mol) = ' + display(usable))
print('Target capture rate (mol/h) = ' + display(rate))
print('Service duration (h) = ' + display(service))
print('Gross water (m³) = ' + display(treated))
print('Treated bed volumes (dimensionless) = ' + display(bedvol))
print('Waste/rinse water (m³) = ' + display(waste))
print('Net treated water (m³) = ' + display(net))
print('Single-bed net productivity (m³/h) = ' + display(average))
print('Two-bed nominal margin (h) = ' + display(margin))
