# Turbulent film and dropwise condensation
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH10 | Inputs in the documented units
hf = 6000  # Filmwise coefficient (W/(m²·K))
f = 0  # Dropwise area fraction (dimensionless)
Efac = 5  # Dropwise / film coefficient ratio (dimensionless)
hc = 2000  # Coolant coefficient (W/(m²·K))
dt = 15  # Mean driving difference (K)

# Calculate in the stated order; retain full precision.
hs = hf*(1+f*(Efac-1))  # Condensing-side coefficient (W/(m²·K))
u = 1/(1/hs+0.0001+1/hc)  # Overall coefficient (W/(m²·K))
q = u*dt/1000  # Heat flux (kW/m²)
fraction = u/hs  # Condensing resistance fraction (dimensionless)
umax = 1/(0.0001+1/hc)  # Asymptotic U ceiling (W/(m²·K))

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Condensing-side coefficient: ' + display(hs, 0) + ' W/(m²·K)')
print('Overall coefficient: ' + display(u, 0) + ' W/(m²·K)')
print('Heat flux: ' + display(q, 2) + ' kW/m²')
print('Condensing resistance fraction: ' + display(fraction, 3) + '')
print('Asymptotic U ceiling: ' + display(umax, 0) + ' W/(m²·K)')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH10 | Inputs in the documented units
hf = 6000  # Filmwise coefficient (W/(m²·K))
f = 0.7  # Dropwise area fraction (dimensionless)
Efac = 5  # Dropwise / film coefficient ratio (dimensionless)
hc = 2000  # Coolant coefficient (W/(m²·K))
dt = 15  # Mean driving difference (K)

# Calculate in the stated order; retain full precision.
hs = hf*(1+f*(Efac-1))  # Condensing-side coefficient (W/(m²·K))
u = 1/(1/hs+0.0001+1/hc)  # Overall coefficient (W/(m²·K))
q = u*dt/1000  # Heat flux (kW/m²)
fraction = u/hs  # Condensing resistance fraction (dimensionless)
umax = 1/(0.0001+1/hc)  # Asymptotic U ceiling (W/(m²·K))

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Condensing-side coefficient: ' + display(hs, 0) + ' W/(m²·K)')
print('Overall coefficient: ' + display(u, 0) + ' W/(m²·K)')
print('Heat flux: ' + display(q, 2) + ' kW/m²')
print('Condensing resistance fraction: ' + display(fraction, 3) + '')
print('Asymptotic U ceiling: ' + display(umax, 0) + ' W/(m²·K)')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH10 | Inputs in the documented units
hf = 6000  # Filmwise coefficient (W/(m²·K))
f = 0.7  # Dropwise area fraction (dimensionless)
Efac = 5  # Dropwise / film coefficient ratio (dimensionless)
hc = 5000  # Coolant coefficient (W/(m²·K))
dt = 15  # Mean driving difference (K)

# Calculate in the stated order; retain full precision.
hs = hf*(1+f*(Efac-1))  # Condensing-side coefficient (W/(m²·K))
u = 1/(1/hs+0.0001+1/hc)  # Overall coefficient (W/(m²·K))
q = u*dt/1000  # Heat flux (kW/m²)
fraction = u/hs  # Condensing resistance fraction (dimensionless)
umax = 1/(0.0001+1/hc)  # Asymptotic U ceiling (W/(m²·K))

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Condensing-side coefficient: ' + display(hs, 0) + ' W/(m²·K)')
print('Overall coefficient: ' + display(u, 0) + ' W/(m²·K)')
print('Heat flux: ' + display(q, 2) + ' kW/m²')
print('Condensing resistance fraction: ' + display(fraction, 3) + '')
print('Asymptotic U ceiling: ' + display(umax, 0) + ' W/(m²·K)')

print()