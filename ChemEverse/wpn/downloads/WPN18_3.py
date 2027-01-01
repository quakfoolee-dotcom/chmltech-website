# WPN18 · Dynamic operation and reliability
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

initial = 80  # Starting volume (m³)
maximum = 300  # Operating ceiling (m³)
start = 2  # Starting assay (kg/m³)
inlet = 10  # Outage feed assay (kg/m³)
limit = 8  # Restart assay limit (kg/m³)
flow = 4  # Outage inflow (m³/h)
duration = 24  # Outage duration (h)
capacity = 16  # Restart capacity (m³/h)

space = maximum-initial  # Available volume (m³)
quality = initial*(limit-start)/(inlet-limit)  # Quality allowance (m³)
first = min(space,quality)/flow  # Time to first limit (h)
margin = first-duration  # Time margin (h)
held = min(flow*duration,space,quality)  # Admitted backlog (m³)
divert = flow*duration-held  # Separate diversion (m³)
assay = (initial*start+held*inlet)/(initial+held)  # Assay at restart (kg/m³)
recover = held/(capacity-flow)  # Level recovery time (h)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Available volume (m³) = ' + display(space))
print('Quality allowance (m³) = ' + display(quality))
print('Time to first limit (h) = ' + display(first))
print('Time margin (h) = ' + display(margin))
print('Admitted backlog (m³) = ' + display(held))
print('Separate diversion (m³) = ' + display(divert))
print('Assay at restart (kg/m³) = ' + display(assay))
print('Level recovery time (h) = ' + display(recover))
