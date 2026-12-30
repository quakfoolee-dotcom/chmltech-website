# Two-Phase Flow Regimes & Flow Maps
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH03 | Inputs in the documented units
jg = 9  # Gas superficial speed (m/s)
jl = 1.2  # Liquid superficial speed (m/s)
diam = 0.05  # Internal diameter (m)

# Calculate in the stated order; retain full precision.
rel = 998*jl*diam/0.001  # Liquid Reynolds number (dimensionless)
reg = 1.2*jg*diam/0.000018  # Gas Reynolds number (dimensionless)
fr = jg*sqrt(1.2/(9.81*diam*(998-1.2)))  # Modified gas Froude (dimensionless)
we = 1.2*jg**2*diam/0.072  # Gas Weber number (dimensionless)
gl = 0.3164*rel**(-0.25)*998*jl**2/(2*diam)  # Liquid-only gradient (Pa/m)
gg = 0.3164*reg**(-0.25)*1.2*jg**2/(2*diam)  # Gas-only gradient (Pa/m)
xx = sqrt(gl/gg)  # Martinelli coordinate (dimensionless)
kk = fr*sqrt(rel)  # Illustrative K coordinate (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Liquid Reynolds number: ' + display(rel, 0) + '')
print('Gas Reynolds number: ' + display(reg, 0) + '')
print('Modified gas Froude: ' + display(fr, 3) + '')
print('Gas Weber number: ' + display(we, 2) + '')
print('Liquid-only gradient: ' + display(gl, 1) + ' Pa/m')
print('Gas-only gradient: ' + display(gg, 1) + ' Pa/m')
print('Martinelli coordinate: ' + display(xx, 3) + '')
print('Illustrative K coordinate: ' + display(kk, 2) + '')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH03 | Inputs in the documented units
jg = 18  # Gas superficial speed (m/s)
jl = 1.2  # Liquid superficial speed (m/s)
diam = 0.05  # Internal diameter (m)

# Calculate in the stated order; retain full precision.
rel = 998*jl*diam/0.001  # Liquid Reynolds number (dimensionless)
reg = 1.2*jg*diam/0.000018  # Gas Reynolds number (dimensionless)
fr = jg*sqrt(1.2/(9.81*diam*(998-1.2)))  # Modified gas Froude (dimensionless)
we = 1.2*jg**2*diam/0.072  # Gas Weber number (dimensionless)
gl = 0.3164*rel**(-0.25)*998*jl**2/(2*diam)  # Liquid-only gradient (Pa/m)
gg = 0.3164*reg**(-0.25)*1.2*jg**2/(2*diam)  # Gas-only gradient (Pa/m)
xx = sqrt(gl/gg)  # Martinelli coordinate (dimensionless)
kk = fr*sqrt(rel)  # Illustrative K coordinate (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Liquid Reynolds number: ' + display(rel, 0) + '')
print('Gas Reynolds number: ' + display(reg, 0) + '')
print('Modified gas Froude: ' + display(fr, 3) + '')
print('Gas Weber number: ' + display(we, 2) + '')
print('Liquid-only gradient: ' + display(gl, 1) + ' Pa/m')
print('Gas-only gradient: ' + display(gg, 1) + ' Pa/m')
print('Martinelli coordinate: ' + display(xx, 3) + '')
print('Illustrative K coordinate: ' + display(kk, 2) + '')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH03 | Inputs in the documented units
jg = 18  # Gas superficial speed (m/s)
jl = 2  # Liquid superficial speed (m/s)
diam = 0.05  # Internal diameter (m)

# Calculate in the stated order; retain full precision.
rel = 998*jl*diam/0.001  # Liquid Reynolds number (dimensionless)
reg = 1.2*jg*diam/0.000018  # Gas Reynolds number (dimensionless)
fr = jg*sqrt(1.2/(9.81*diam*(998-1.2)))  # Modified gas Froude (dimensionless)
we = 1.2*jg**2*diam/0.072  # Gas Weber number (dimensionless)
gl = 0.3164*rel**(-0.25)*998*jl**2/(2*diam)  # Liquid-only gradient (Pa/m)
gg = 0.3164*reg**(-0.25)*1.2*jg**2/(2*diam)  # Gas-only gradient (Pa/m)
xx = sqrt(gl/gg)  # Martinelli coordinate (dimensionless)
kk = fr*sqrt(rel)  # Illustrative K coordinate (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Liquid Reynolds number: ' + display(rel, 0) + '')
print('Gas Reynolds number: ' + display(reg, 0) + '')
print('Modified gas Froude: ' + display(fr, 3) + '')
print('Gas Weber number: ' + display(we, 2) + '')
print('Liquid-only gradient: ' + display(gl, 1) + ' Pa/m')
print('Gas-only gradient: ' + display(gg, 1) + ' Pa/m')
print('Martinelli coordinate: ' + display(xx, 3) + '')
print('Illustrative K coordinate: ' + display(kk, 2) + '')

print()