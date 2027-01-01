# WPN12 · Product qualification and market limits
# Synthetic example 1
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

capture = 90  # Capture (%)
limit = 0.3  # Chloride limit (%)
high = 0.4  # Upper assay (%)
demand = 300  # Internal requirement (kg/d)
buyer = 200  # Buyer capacity (kg/d)

collected = 1000*capture/100  # Captured mass (kg/d)
finished = 0.9*collected  # Finished dry mass (kg/d)
passed = min(1,(limit-0.1)/(high-0.1))  # Passing fraction (1)
qualified = passed*finished  # Qualified dry mass (kg/d)
inside = min(demand,qualified)  # Internal substitution (kg/d)
sale = min(buyer,qualified-inside)  # Sold mass (kg/d)
residue = 1000-inside-sale  # Managed residual (kg/d)
value = 0.6*inside+0.25*sale-0.08*collected-0.12*residue  # Daily contribution (CAD/d)
util = 100*(inside+sale)/1000  # Placed fraction (%)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Captured mass (kg/d) = ' + display(collected))
print('Finished dry mass (kg/d) = ' + display(finished))
print('Passing fraction (dimensionless) = ' + display(passed))
print('Qualified dry mass (kg/d) = ' + display(qualified))
print('Internal substitution (kg/d) = ' + display(inside))
print('Sold mass (kg/d) = ' + display(sale))
print('Managed residual (kg/d) = ' + display(residue))
print('Daily contribution (CAD/d) = ' + display(value))
print('Placed fraction (%) = ' + display(util))
