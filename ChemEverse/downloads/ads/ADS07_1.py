# ADS07 · Breakthrough curves and mass-transfer zones
# Synthetic example 1
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

midpoint = 80  # 50% breakthrough (min)
width = 30  # Whole ramp duration (min)
threshold = 0.05  # Allowable outlet/feed ratio (1)
feedflow = 2  # Feed flow (L/min)
feedconc = 20  # Feed concentration (mg/L)
bedlength = 1  # Bed length (m)

start = midpoint-width/2  # Ramp begins (min)
end = midpoint+width/2  # Ramp ends (min)
breaktime = start+threshold*width  # Breakthrough time (min)
feedmass = feedflow*feedconc*breaktime  # Input mass to breakthrough (mg)
escape = 0.5*feedflow*feedconc*width*threshold**2  # Escaped mass to breakthrough (mg)
captured = feedmass-escape  # Net captured mass to breakthrough (mg)
capacity = feedflow*feedconc*midpoint  # Final net capacity (mg)
utilization = 100*captured/capacity  # Capacity utilization (%)
unused = bedlength*(1-utilization/100)  # Equivalent unused bed length (m)
frontlength = bedlength*width/midpoint  # Constant-pattern MTZ length proxy (m)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Ramp begins (min) = ' + display(start))
print('Ramp ends (min) = ' + display(end))
print('Breakthrough time (min) = ' + display(breaktime))
print('Input mass to breakthrough (mg) = ' + display(feedmass))
print('Escaped mass to breakthrough (mg) = ' + display(escape))
print('Net captured mass to breakthrough (mg) = ' + display(captured))
print('Final net capacity (mg) = ' + display(capacity))
print('Capacity utilization (%) = ' + display(utilization))
print('Equivalent unused bed length (m) = ' + display(unused))
print('Constant-pattern MTZ length proxy (m) = ' + display(frontlength))
