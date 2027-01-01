# WPN20 · Capstone · Defend the industrial water retrofit
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

reuse = 400  # Qualified upstream return (m³/d)
share = 0  # Fraction treated at terminal stage (1)
yieldw = 0.9  # Accepted condensate fraction (1)
tracer = 12  # Tracer at splitter (kg/d)
solid = 2000  # Dry shipment capacity at full treatment (kg/d)
spec = 0.003  # Tracer mass limit (1)

tail = 1000-200-reuse  # Residual water to splitter (m³/d)
drain = tail*(1-share)  # Liquid discharge (m³/d)
distill = tail*share*yieldw  # Accepted condensate (m³/d)
loss = 200+tail*share*(1-yieldw)  # Total nonliquid water exits (m³/d)
fresh = 1000-reuse-distill  # Freshwater intake (m³/d)
margin = 400-fresh  # Intake headroom (m³/d)
liquid = tracer*(1-share)  # Tracer to liquid outlet (kg/d)
sales = min(tracer*share,solid*share*spec)  # Maximum tracer in qualified product (kg/d)
residue = tracer*share-sales  # Minimum tracer in other solids (kg/d)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Residual water to splitter (m³/d) = ' + display(tail))
print('Liquid discharge (m³/d) = ' + display(drain))
print('Accepted condensate (m³/d) = ' + display(distill))
print('Total nonliquid water exits (m³/d) = ' + display(loss))
print('Freshwater intake (m³/d) = ' + display(fresh))
print('Intake headroom (m³/d) = ' + display(margin))
print('Tracer to liquid outlet (kg/d) = ' + display(liquid))
print('Maximum tracer in qualified product (kg/d) = ' + display(sales))
print('Minimum tracer in other solids (kg/d) = ' + display(residue))
