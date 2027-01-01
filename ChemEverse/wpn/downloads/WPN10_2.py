# WPN10 · Selective precipitation and solids recovery
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

ph = 10  # Trial pH (1)
feed = 10  # Feed manganese (mmol/L)
loss = 8  # Target solids loss (%)
gang = 15  # Dry gangue (kg/d)
moist = 60  # Wet basis moisture (%)

resid = 10**(18-2*ph)  # Residual manganese (mmol/L)
extent = 100*(feed-resid)  # Manganese precipitated (mol/d)
base = 2*extent  # Hydroxide bound (mol/d)
target = 0.08895*extent*(1-loss/100)  # Retained hydroxide (kg/d)
dry = target+gang  # Dry cake (kg/d)
grade = 100*target/dry  # Hydroxide grade (%)
wet = dry/(1-moist/100)  # Wet cake (kg/d)
yieldpct = 100*(1-resid/feed)*(1-loss/100)  # Mn recovery (%)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Residual manganese (mmol/L) = ' + display(resid))
print('Manganese precipitated (mol/d) = ' + display(extent))
print('Hydroxide bound (mol/d) = ' + display(base))
print('Retained hydroxide (kg/d) = ' + display(target))
print('Dry cake (kg/d) = ' + display(dry))
print('Hydroxide grade (%) = ' + display(grade))
print('Wet cake (kg/d) = ' + display(wet))
print('Mn recovery (%) = ' + display(yieldpct))
