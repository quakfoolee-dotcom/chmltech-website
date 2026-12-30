# Bubble Nucleation, Growth & Departure
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH02 | Inputs in the documented units
dt = 3  # Liquid superheat (K)
theta = 40  # Contact angle (deg)
tm = 5  # Growth interval (ms)

# Calculate in the stated order; retain full precision.
dp = 3610*dt/1000  # Driving pressure increment (kPa)
rc = 2*0.059/(dp*1000)*1e6  # Critical embryo radius (µm)
barrier = 16*pi*0.059**3/(3*(dp*1000)**2)*1e12  # Formation barrier (pJ)
diam = 2*sqrt((rc/1e6)**2+2*0.679*dt*(tm/1000)/(0.598*2257000))*1000  # Thermal growth diameter (mm)
dep = 0.0208*theta*sqrt(0.059/(9.81*(958-0.598)))*1000  # Estimated departure diameter (mm)
ratio = diam/dep  # Growth-to-departure diameter ratio (fraction)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Driving pressure increment: ' + display(dp, 2) + ' kPa')
print('Critical embryo radius: ' + display(rc, 2) + ' µm')
print('Formation barrier: ' + display(barrier, 3) + ' pJ')
print('Thermal growth diameter: ' + display(diam, 3) + ' mm')
print('Estimated departure diameter: ' + display(dep, 3) + ' mm')
print('Growth-to-departure diameter ratio: ' + display(ratio, 3) + '')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH02 | Inputs in the documented units
dt = 10  # Liquid superheat (K)
theta = 40  # Contact angle (deg)
tm = 5  # Growth interval (ms)

# Calculate in the stated order; retain full precision.
dp = 3610*dt/1000  # Driving pressure increment (kPa)
rc = 2*0.059/(dp*1000)*1e6  # Critical embryo radius (µm)
barrier = 16*pi*0.059**3/(3*(dp*1000)**2)*1e12  # Formation barrier (pJ)
diam = 2*sqrt((rc/1e6)**2+2*0.679*dt*(tm/1000)/(0.598*2257000))*1000  # Thermal growth diameter (mm)
dep = 0.0208*theta*sqrt(0.059/(9.81*(958-0.598)))*1000  # Estimated departure diameter (mm)
ratio = diam/dep  # Growth-to-departure diameter ratio (fraction)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Driving pressure increment: ' + display(dp, 2) + ' kPa')
print('Critical embryo radius: ' + display(rc, 2) + ' µm')
print('Formation barrier: ' + display(barrier, 3) + ' pJ')
print('Thermal growth diameter: ' + display(diam, 3) + ' mm')
print('Estimated departure diameter: ' + display(dep, 3) + ' mm')
print('Growth-to-departure diameter ratio: ' + display(ratio, 3) + '')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH02 | Inputs in the documented units
dt = 10  # Liquid superheat (K)
theta = 70  # Contact angle (deg)
tm = 5  # Growth interval (ms)

# Calculate in the stated order; retain full precision.
dp = 3610*dt/1000  # Driving pressure increment (kPa)
rc = 2*0.059/(dp*1000)*1e6  # Critical embryo radius (µm)
barrier = 16*pi*0.059**3/(3*(dp*1000)**2)*1e12  # Formation barrier (pJ)
diam = 2*sqrt((rc/1e6)**2+2*0.679*dt*(tm/1000)/(0.598*2257000))*1000  # Thermal growth diameter (mm)
dep = 0.0208*theta*sqrt(0.059/(9.81*(958-0.598)))*1000  # Estimated departure diameter (mm)
ratio = diam/dep  # Growth-to-departure diameter ratio (fraction)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Driving pressure increment: ' + display(dp, 2) + ' kPa')
print('Critical embryo radius: ' + display(rc, 2) + ' µm')
print('Formation barrier: ' + display(barrier, 3) + ' pJ')
print('Thermal growth diameter: ' + display(diam, 3) + ' mm')
print('Estimated departure diameter: ' + display(dep, 3) + ' mm')
print('Growth-to-departure diameter ratio: ' + display(ratio, 3) + '')

print()