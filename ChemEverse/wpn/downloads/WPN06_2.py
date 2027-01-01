# WPN06 · Countercurrent rinsing and batch washing
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

hold = 2  # Retained liquor (L/batch)
wash = 8  # Purchased wash (L/batch)
eff = 0.5  # Participating fraction (1)
feed = 850  # Initial solute (mg/L)

active = wash*eff  # Active wash (L/batch)
ratio = active/hold  # Wash ratio (1)
factor = 1+ratio+ratio**2+ratio**3  # Three-stage dilution (1)
last = feed/factor  # Final liquor (mg/L)
second = last*(1+ratio)  # Second-stage liquor (mg/L)
first = last*(1+ratio+ratio**2)  # First-stage liquor (mg/L)
single = feed/(1+ratio)  # Single contact (mg/L)
removed = first*active  # Solute in wash outlet (mg/batch)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Active wash (L/batch) = ' + display(active))
print('Wash ratio (dimensionless) = ' + display(ratio))
print('Three-stage dilution (dimensionless) = ' + display(factor))
print('Final liquor (mg/L) = ' + display(last))
print('Second-stage liquor (mg/L) = ' + display(second))
print('First-stage liquor (mg/L) = ' + display(first))
print('Single contact (mg/L) = ' + display(single))
print('Solute in wash outlet (mg/batch) = ' + display(removed))
