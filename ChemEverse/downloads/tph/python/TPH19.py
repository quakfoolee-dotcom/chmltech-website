# Scale-up, fouling and thermal-performance verification
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH19 | Inputs in the documented units
hi = 3000  # Tube-side film coefficient (W/(m²·K))
ho = 6000  # Phase-change film coefficient (W/(m²·K))
rf = 0  # Combined fouling resistance (m²·K/W)
q = 450  # Required thermal duty (kW)
dt = 15  # Log mean temperature difference (K)

# Calculate in the stated order; retain full precision.
r0 = 1/hi+0.00008+1/ho  # Clean resistance (m²·K/W)
uc = 1/r0  # Clean overall coefficient (W/(m²·K))
uf = 1/(r0+rf)  # Fouled overall coefficient (W/(m²·K))
ac = 1000*q/(uc*dt)  # Clean area (m²)
af = 1000*q/(uf*dt)  # Required fouled area (m²)
extra = 100*(af/ac-1)  # Area increase (%)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Clean resistance: ' + display(r0, 6) + ' m²·K/W')
print('Clean overall coefficient: ' + display(uc, 1) + ' W/(m²·K)')
print('Fouled overall coefficient: ' + display(uf, 1) + ' W/(m²·K)')
print('Clean area: ' + display(ac, 2) + ' m²')
print('Required fouled area: ' + display(af, 2) + ' m²')
print('Area increase: ' + display(extra, 1) + ' %')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH19 | Inputs in the documented units
hi = 3000  # Tube-side film coefficient (W/(m²·K))
ho = 6000  # Phase-change film coefficient (W/(m²·K))
rf = 0.00025  # Combined fouling resistance (m²·K/W)
q = 450  # Required thermal duty (kW)
dt = 15  # Log mean temperature difference (K)

# Calculate in the stated order; retain full precision.
r0 = 1/hi+0.00008+1/ho  # Clean resistance (m²·K/W)
uc = 1/r0  # Clean overall coefficient (W/(m²·K))
uf = 1/(r0+rf)  # Fouled overall coefficient (W/(m²·K))
ac = 1000*q/(uc*dt)  # Clean area (m²)
af = 1000*q/(uf*dt)  # Required fouled area (m²)
extra = 100*(af/ac-1)  # Area increase (%)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Clean resistance: ' + display(r0, 6) + ' m²·K/W')
print('Clean overall coefficient: ' + display(uc, 1) + ' W/(m²·K)')
print('Fouled overall coefficient: ' + display(uf, 1) + ' W/(m²·K)')
print('Clean area: ' + display(ac, 2) + ' m²')
print('Required fouled area: ' + display(af, 2) + ' m²')
print('Area increase: ' + display(extra, 1) + ' %')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH19 | Inputs in the documented units
hi = 1500  # Tube-side film coefficient (W/(m²·K))
ho = 6000  # Phase-change film coefficient (W/(m²·K))
rf = 0.00025  # Combined fouling resistance (m²·K/W)
q = 450  # Required thermal duty (kW)
dt = 15  # Log mean temperature difference (K)

# Calculate in the stated order; retain full precision.
r0 = 1/hi+0.00008+1/ho  # Clean resistance (m²·K/W)
uc = 1/r0  # Clean overall coefficient (W/(m²·K))
uf = 1/(r0+rf)  # Fouled overall coefficient (W/(m²·K))
ac = 1000*q/(uc*dt)  # Clean area (m²)
af = 1000*q/(uf*dt)  # Required fouled area (m²)
extra = 100*(af/ac-1)  # Area increase (%)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Clean resistance: ' + display(r0, 6) + ' m²·K/W')
print('Clean overall coefficient: ' + display(uc, 1) + ' W/(m²·K)')
print('Fouled overall coefficient: ' + display(uf, 1) + ' W/(m²·K)')
print('Clean area: ' + display(ac, 2) + ' m²')
print('Required fouled area: ' + display(af, 2) + ' m²')
print('Area increase: ' + display(extra, 1) + ' %')

print()