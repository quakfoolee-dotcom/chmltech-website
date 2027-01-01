# WPN17 · Integrated network optimization
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

demand = 100  # Wash demand (m³/d)
supply = 80  # Return available (m³/d)
raw = 200  # Raw tracer assay (mg/L)
limit = 80  # Header limit (mg/L)
remove = 0.75  # Polisher removal (1)
price = 1.5  # Freshwater tariff (CAD/m³)
charge = 0.5  # Polishing charge (CAD/m³)
fee = 50  # Daily installation charge (CAD/d)

clean = raw*(1-remove)  # Polished assay (mg/L)
direct = min(supply,demand,demand*limit/raw)  # Optimal raw reuse (m³/d)
treat = min(supply,demand,demand*limit/clean)  # Optimal polished reuse (m³/d)
base = price*(demand-direct)  # Best raw-layout cost (CAD/d)
upgrade = price*(demand-treat)+charge*treat+fee  # Best polished-layout cost (CAD/d)
save = base-upgrade  # Net benefit of polishing (CAD/d)
opt = min(base,upgrade)  # Minimum daily cost (CAD/d)
lower = min(base,upgrade-fee)  # Relaxed lower bound (CAD/d)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Polished assay (mg/L) = ' + display(clean))
print('Optimal raw reuse (m³/d) = ' + display(direct))
print('Optimal polished reuse (m³/d) = ' + display(treat))
print('Best raw-layout cost (CAD/d) = ' + display(base))
print('Best polished-layout cost (CAD/d) = ' + display(upgrade))
print('Net benefit of polishing (CAD/d) = ' + display(save))
print('Minimum daily cost (CAD/d) = ' + display(opt))
print('Relaxed lower bound (CAD/d) = ' + display(lower))
