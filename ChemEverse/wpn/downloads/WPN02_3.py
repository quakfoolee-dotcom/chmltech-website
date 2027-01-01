# WPN02 · Data reconciliation and measurement design
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

fin = 1020  # Measured intake (m³/d)
eff = 790  # Measured discharge (m³/d)
loss = 200  # Measured losses (m³/d)
sf = 40  # Intake standard deviation (m³/d)
sd = 20  # Discharge standard deviation (m³/d)
sl = 10  # Loss standard deviation (m³/d)

gap = fin-eff-loss  # Raw closure (m³/d)
varsum = sf**2+sd**2+sl**2  # Closure variance (m⁶/d²)
zscore = gap/sqrt(varsum)  # Standardized closure (1)
fitin = fin-gap*sf**2/varsum  # Reconciled intake (m³/d)
fitout = eff+gap*sd**2/varsum  # Reconciled discharge (m³/d)
fitloss = loss+gap*sl**2/varsum  # Reconciled losses (m³/d)
fitunc = sd*sqrt(1-sd**2/varsum)  # Fitted discharge uncertainty (m³/d)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Raw closure (m³/d) = ' + display(gap))
print('Closure variance (m⁶/d²) = ' + display(varsum))
print('Standardized closure (dimensionless) = ' + display(zscore))
print('Reconciled intake (m³/d) = ' + display(fitin))
print('Reconciled discharge (m³/d) = ' + display(fitout))
print('Reconciled losses (m³/d) = ' + display(fitloss))
print('Fitted discharge uncertainty (m³/d) = ' + display(fitunc))
