# Condensation inside horizontal and vertical tubes
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH11 | Inputs in the documented units
G = 400  # Mass flux (kg/(m²·s))
D = 0.016  # Inner diameter (m)
x = 0.8  # Local vapor quality (dimensionless)
pr = 0.2  # Reduced saturation pressure (dimensionless)
dt = 5  # Vapour-to-wall temperature difference (K)

# Calculate in the stated order; retain full precision.
re = G*D/0.0002  # Liquid-only Reynolds number (dimensionless)
prandtl = 1700*0.0002/0.12  # Liquid Prandtl number (dimensionless)
hlo = 0.023*0.12/D*re**0.8*prandtl**0.4  # Liquid-only h (W/(m²·K))
htp = hlo*((1-x)**0.8+3.8*x**0.76*(1-x)**0.04/pr**0.38)  # Shah condensation coefficient (W/(m²·K))
qline = htp*pi*D*dt/1000  # Heat removed per metre (kW/m)
slope = qline/(G*pi*D**2/4*200)  # Magnitude of quality decrease per metre (1/m)
fr = G**2/(850**2*9.81*D)  # Liquid-only Froude number (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Liquid-only Reynolds number: ' + display(re, 0) + '')
print('Liquid Prandtl number: ' + display(prandtl, 2) + '')
print('Liquid-only h: ' + display(hlo, 0) + ' W/(m²·K)')
print('Shah condensation coefficient: ' + display(htp, 0) + ' W/(m²·K)')
print('Heat removed per metre: ' + display(qline, 3) + ' kW/m')
print('Magnitude of quality decrease per metre: ' + display(slope, 4) + ' 1/m')
print('Liquid-only Froude number: ' + display(fr, 3) + '')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH11 | Inputs in the documented units
G = 400  # Mass flux (kg/(m²·s))
D = 0.016  # Inner diameter (m)
x = 0.2  # Local vapor quality (dimensionless)
pr = 0.2  # Reduced saturation pressure (dimensionless)
dt = 5  # Vapour-to-wall temperature difference (K)

# Calculate in the stated order; retain full precision.
re = G*D/0.0002  # Liquid-only Reynolds number (dimensionless)
prandtl = 1700*0.0002/0.12  # Liquid Prandtl number (dimensionless)
hlo = 0.023*0.12/D*re**0.8*prandtl**0.4  # Liquid-only h (W/(m²·K))
htp = hlo*((1-x)**0.8+3.8*x**0.76*(1-x)**0.04/pr**0.38)  # Shah condensation coefficient (W/(m²·K))
qline = htp*pi*D*dt/1000  # Heat removed per metre (kW/m)
slope = qline/(G*pi*D**2/4*200)  # Magnitude of quality decrease per metre (1/m)
fr = G**2/(850**2*9.81*D)  # Liquid-only Froude number (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Liquid-only Reynolds number: ' + display(re, 0) + '')
print('Liquid Prandtl number: ' + display(prandtl, 2) + '')
print('Liquid-only h: ' + display(hlo, 0) + ' W/(m²·K)')
print('Shah condensation coefficient: ' + display(htp, 0) + ' W/(m²·K)')
print('Heat removed per metre: ' + display(qline, 3) + ' kW/m')
print('Magnitude of quality decrease per metre: ' + display(slope, 4) + ' 1/m')
print('Liquid-only Froude number: ' + display(fr, 3) + '')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH11 | Inputs in the documented units
G = 700  # Mass flux (kg/(m²·s))
D = 0.016  # Inner diameter (m)
x = 0.8  # Local vapor quality (dimensionless)
pr = 0.2  # Reduced saturation pressure (dimensionless)
dt = 5  # Vapour-to-wall temperature difference (K)

# Calculate in the stated order; retain full precision.
re = G*D/0.0002  # Liquid-only Reynolds number (dimensionless)
prandtl = 1700*0.0002/0.12  # Liquid Prandtl number (dimensionless)
hlo = 0.023*0.12/D*re**0.8*prandtl**0.4  # Liquid-only h (W/(m²·K))
htp = hlo*((1-x)**0.8+3.8*x**0.76*(1-x)**0.04/pr**0.38)  # Shah condensation coefficient (W/(m²·K))
qline = htp*pi*D*dt/1000  # Heat removed per metre (kW/m)
slope = qline/(G*pi*D**2/4*200)  # Magnitude of quality decrease per metre (1/m)
fr = G**2/(850**2*9.81*D)  # Liquid-only Froude number (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Liquid-only Reynolds number: ' + display(re, 0) + '')
print('Liquid Prandtl number: ' + display(prandtl, 2) + '')
print('Liquid-only h: ' + display(hlo, 0) + ' W/(m²·K)')
print('Shah condensation coefficient: ' + display(htp, 0) + ' W/(m²·K)')
print('Heat removed per metre: ' + display(qline, 3) + ' kW/m')
print('Magnitude of quality decrease per metre: ' + display(slope, 4) + ' 1/m')
print('Liquid-only Froude number: ' + display(fr, 3) + '')

print()