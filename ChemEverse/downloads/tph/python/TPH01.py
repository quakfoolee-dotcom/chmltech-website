# Thermodynamics of Liquid–Vapour Phase Change
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH01 | Inputs in the documented units
temp = 360  # Saturation temperature (K)
hex = 80  # Inlet enthalpy excess (kJ/kg)
md = 1.5  # Feed mass flow (kg/s)

# Calculate in the stated order; retain full precision.
ps = 101.325*exp(2257000/461.5*(1/373.15-1/temp))  # Saturation pressure (kPa)
slope = ps*2257000/(461.5*temp**2)  # Local saturation slope (kPa/K)
rho = ps*1000/(461.5*temp)  # Vapour density (kg/m³)
quality = hex/2257  # Vapour mass fraction (fraction)
void = (quality/rho)/(quality/rho+(1-quality)/958)  # Vapour volume fraction (fraction)
vg = md*quality/rho  # Vapour volumetric flow (m³/s)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Saturation pressure: ' + display(ps, 2) + ' kPa')
print('Local saturation slope: ' + display(slope, 3) + ' kPa/K')
print('Vapour density: ' + display(rho, 4) + ' kg/m³')
print('Vapour mass fraction: ' + display(quality, 4) + '')
print('Vapour volume fraction: ' + display(void, 4) + '')
print('Vapour volumetric flow: ' + display(vg, 3) + ' m³/s')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH01 | Inputs in the documented units
temp = 390  # Saturation temperature (K)
hex = 80  # Inlet enthalpy excess (kJ/kg)
md = 1.5  # Feed mass flow (kg/s)

# Calculate in the stated order; retain full precision.
ps = 101.325*exp(2257000/461.5*(1/373.15-1/temp))  # Saturation pressure (kPa)
slope = ps*2257000/(461.5*temp**2)  # Local saturation slope (kPa/K)
rho = ps*1000/(461.5*temp)  # Vapour density (kg/m³)
quality = hex/2257  # Vapour mass fraction (fraction)
void = (quality/rho)/(quality/rho+(1-quality)/958)  # Vapour volume fraction (fraction)
vg = md*quality/rho  # Vapour volumetric flow (m³/s)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Saturation pressure: ' + display(ps, 2) + ' kPa')
print('Local saturation slope: ' + display(slope, 3) + ' kPa/K')
print('Vapour density: ' + display(rho, 4) + ' kg/m³')
print('Vapour mass fraction: ' + display(quality, 4) + '')
print('Vapour volume fraction: ' + display(void, 4) + '')
print('Vapour volumetric flow: ' + display(vg, 3) + ' m³/s')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH01 | Inputs in the documented units
temp = 373  # Saturation temperature (K)
hex = 180  # Inlet enthalpy excess (kJ/kg)
md = 2.0  # Feed mass flow (kg/s)

# Calculate in the stated order; retain full precision.
ps = 101.325*exp(2257000/461.5*(1/373.15-1/temp))  # Saturation pressure (kPa)
slope = ps*2257000/(461.5*temp**2)  # Local saturation slope (kPa/K)
rho = ps*1000/(461.5*temp)  # Vapour density (kg/m³)
quality = hex/2257  # Vapour mass fraction (fraction)
void = (quality/rho)/(quality/rho+(1-quality)/958)  # Vapour volume fraction (fraction)
vg = md*quality/rho  # Vapour volumetric flow (m³/s)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Saturation pressure: ' + display(ps, 2) + ' kPa')
print('Local saturation slope: ' + display(slope, 3) + ' kPa/K')
print('Vapour density: ' + display(rho, 4) + ' kg/m³')
print('Vapour mass fraction: ' + display(quality, 4) + '')
print('Vapour volume fraction: ' + display(void, 4) + '')
print('Vapour volumetric flow: ' + display(vg, 3) + ' m³/s')

print()