# ADS14 · Multi-bed cyclic systems
# Synthetic example 1
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

ph = 16  # Initial donor pressure (absolute) (bar)
pl = 1.5  # Initial receiver pressure (absolute) (bar)
voidv = 0.12  # Effective void volume per bed (m³)
alpha = 0.25  # Exchange completion fraction (1)
slot = 60  # Duration of plant slot (s)
flow = 6  # Plant feed rate (mol/s)

peq = (ph+pl)/2  # Ideal common pressure (bar)
dp = alpha*(ph-pl)/2  # Receiver pressure gain (bar)
pd = ph-dp  # Donor pressure after donation (bar)
pr = pl+dp  # Receiver pressure after exchange (bar)
neq = 100000*voidv*dp/(8.314462618*300)  # Void gas transferred (mol)
base_make = 100000*voidv*(ph-pl)/(8.314462618*300)  # Baseline gas makeup (mol)
makeup = base_make-neq  # Residual gas makeup (mol)
saved = 100*neq/base_make  # Fraction of makeup saved (%)
net = 0.75*flow*slot-makeup  # Estimated net export per slot (mol)
rate = 3600*net/slot  # Average export proxy (mol/h)
cycle = 4*slot  # Bed cycle duration (s)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Ideal common pressure (bar) = ' + display(peq))
print('Receiver pressure gain (bar) = ' + display(dp))
print('Donor pressure after donation (bar) = ' + display(pd))
print('Receiver pressure after exchange (bar) = ' + display(pr))
print('Void gas transferred (mol) = ' + display(neq))
print('Baseline gas makeup (mol) = ' + display(base_make))
print('Residual gas makeup (mol) = ' + display(makeup))
print('Fraction of makeup saved (%) = ' + display(saved))
print('Estimated net export per slot (mol) = ' + display(net))
print('Average export proxy (mol/h) = ' + display(rate))
print('Bed cycle duration (s) = ' + display(cycle))
