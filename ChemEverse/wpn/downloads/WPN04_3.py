# WPN04 · Multicontaminant source–sink matching
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

chlor = 180  # Return chloride (mg/L)
sulf = 310  # Return sulfate (mg/L)
demand = 100  # Wash demand (m³/d)
supply = 80  # Return available (m³/d)

rc = demand*(100-20)/(chlor-20)  # Chloride bound (m³/d)
rs = demand*(70-10)/(sulf-10)  # Sulfate bound (m³/d)
reuse = min(rc,rs,demand,supply)  # Maximum return (m³/d)
makeup = demand-reuse  # Freshwater required (m³/d)
unused = supply-reuse  # Return to treatment (m³/d)
cmix = 20+(chlor-20)*reuse/demand  # Blended chloride (mg/L)
smix = 10+(sulf-10)*reuse/demand  # Blended sulfate (mg/L)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Chloride bound (m³/d) = ' + display(rc))
print('Sulfate bound (m³/d) = ' + display(rs))
print('Maximum return (m³/d) = ' + display(reuse))
print('Freshwater required (m³/d) = ' + display(makeup))
print('Return to treatment (m³/d) = ' + display(unused))
print('Blended chloride (mg/L) = ' + display(cmix))
print('Blended sulfate (mg/L) = ' + display(smix))
