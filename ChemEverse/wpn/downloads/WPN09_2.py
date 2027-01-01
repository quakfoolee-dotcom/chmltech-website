# WPN09 · Speciation and scaling constraints
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

ca = 4  # Initial calcium (mmol/kg)
so = 5  # Initial sulfate (mmol/kg)
factor = 4  # Concentration factor (1)
alpha = 0.8  # Free calcium fraction (1)
beta = 0.8  # Free sulfate fraction (1)
gamma = 0.5  # Mean activity coefficient (1)

fc = ca*factor*alpha  # Free calcium (mmol/kg)
fs = so*factor*beta  # Free sulfate (mmol/kg)
iap = gamma**2*(fc/1000)*(fs/1000)  # Ion activity product (1)
ratio = iap/0.000025  # Saturation ratio (1)
si = log10(ratio)  # Saturation index (1)
onset = factor/sqrt(ratio)  # Onset factor (1)
margin = onset-factor  # Factor headroom (1)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Free calcium (mmol/kg) = ' + display(fc))
print('Free sulfate (mmol/kg) = ' + display(fs))
print('Ion activity product (dimensionless) = ' + display(iap))
print('Saturation ratio (dimensionless) = ' + display(ratio))
print('Saturation index (dimensionless) = ' + display(si))
print('Onset factor (dimensionless) = ' + display(onset))
print('Factor headroom (dimensionless) = ' + display(margin))
