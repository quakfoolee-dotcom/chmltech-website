# WPN01 · Plant boundaries and water accounting
# Synthetic example 1
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

fresh = 1000  # Freshwater intake (m³/d)
loss = 200  # Water retained or evaporated (m³/d)
gain = 0  # Net storage gain (m³/d)
recycle = 1500  # Internal return (m³/d)
prod = 50  # Accepted dry product (t/d)

gross = fresh+recycle  # Gross header flow (m³/d)
outlet = fresh-loss-gain  # Liquid effluent (m³/d)
steady = outlet+gain  # Steady equivalent discharge (m³/d)
share = recycle/gross  # Return fraction (1)
intensity = fresh/prod  # Specific withdrawal (m³/t)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Gross header flow (m³/d) = ' + display(gross))
print('Liquid effluent (m³/d) = ' + display(outlet))
print('Steady equivalent discharge (m³/d) = ' + display(steady))
print('Return fraction (dimensionless) = ' + display(share))
print('Specific withdrawal (m³/t) = ' + display(intensity))
