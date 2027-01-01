# WPN11 · Ion exchange and electrochemical recovery
# Synthetic example 1
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

feed = 5  # Inlet target (eq/m³)
outlet = 0.5  # Mean treated target (eq/m³)
cap = 300  # Useful bed capacity (eq)
wash = 3  # Effluent per regeneration (m³)
eta = 0.9  # Current efficiency (1)
share = 0.75  # Target charge share (1)

load = 100*(feed-outlet)  # Target transfer (eq/d)
runs = load/cap  # Bed cycles per day (1/d)
service = 24/runs  # Service interval (h)
waste = runs*wash  # Regeneration residual (m³/d)
current = load*96485/(86400*50*eta*share)  # Required stack current (A)
energy = current*30*24/1000  # Stack electricity (kWh/d)
other = load*(1-share)/share  # Other cation transfer (eq/d)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Target transfer (eq/d) = ' + display(load))
print('Bed cycles per day (1/d) = ' + display(runs))
print('Service interval (h) = ' + display(service))
print('Regeneration residual (m³/d) = ' + display(waste))
print('Required stack current (A) = ' + display(current))
print('Stack electricity (kWh/d) = ' + display(energy))
print('Other cation transfer (eq/d) = ' + display(other))
