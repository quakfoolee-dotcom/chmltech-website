# Void Fraction, Slip Ratio & Pressure Drop
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH04 | Inputs in the documented units
qual = 0.04  # Flow quality (fraction)
slip = 1  # Slip ratio (dimensionless)
mass = 100  # Mass flux (kg/(m² s))
dia = 0.05  # Internal diameter (m)

# Calculate in the stated order; retain full precision.
alpha = 1/(1+slip*0.598/958*(1-qual)/qual)  # Gas void fraction (fraction)
ug = qual*mass/(0.598*alpha)  # Gas in-situ speed (m/s)
ul = (1-qual)*mass/(958*(1-alpha))  # Liquid in-situ speed (m/s)
bulk = 0.598*alpha+958*(1-alpha)  # Bulk inventory density (kg/m³)
grav = bulk*9.81  # Gravity gradient (specified slip) (Pa/m)
hemd = 1/(qual/0.598+(1-qual)/958)  # Homogeneous mixture density (kg/m³)
fr = 0.025*mass**2/(2*dia*hemd)  # HEM friction gradient (Pa/m)
total = fr+hemd*9.81  # HEM total upward gradient (Pa/m)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Gas void fraction: ' + display(alpha, 4) + '')
print('Gas in-situ speed: ' + display(ug, 3) + ' m/s')
print('Liquid in-situ speed: ' + display(ul, 3) + ' m/s')
print('Bulk inventory density: ' + display(bulk, 3) + ' kg/m³')
print('Gravity gradient (specified slip): ' + display(grav, 1) + ' Pa/m')
print('Homogeneous mixture density: ' + display(hemd, 3) + ' kg/m³')
print('HEM friction gradient: ' + display(fr, 1) + ' Pa/m')
print('HEM total upward gradient: ' + display(total, 1) + ' Pa/m')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH04 | Inputs in the documented units
qual = 0.04  # Flow quality (fraction)
slip = 3  # Slip ratio (dimensionless)
mass = 100  # Mass flux (kg/(m² s))
dia = 0.05  # Internal diameter (m)

# Calculate in the stated order; retain full precision.
alpha = 1/(1+slip*0.598/958*(1-qual)/qual)  # Gas void fraction (fraction)
ug = qual*mass/(0.598*alpha)  # Gas in-situ speed (m/s)
ul = (1-qual)*mass/(958*(1-alpha))  # Liquid in-situ speed (m/s)
bulk = 0.598*alpha+958*(1-alpha)  # Bulk inventory density (kg/m³)
grav = bulk*9.81  # Gravity gradient (specified slip) (Pa/m)
hemd = 1/(qual/0.598+(1-qual)/958)  # Homogeneous mixture density (kg/m³)
fr = 0.025*mass**2/(2*dia*hemd)  # HEM friction gradient (Pa/m)
total = fr+hemd*9.81  # HEM total upward gradient (Pa/m)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Gas void fraction: ' + display(alpha, 4) + '')
print('Gas in-situ speed: ' + display(ug, 3) + ' m/s')
print('Liquid in-situ speed: ' + display(ul, 3) + ' m/s')
print('Bulk inventory density: ' + display(bulk, 3) + ' kg/m³')
print('Gravity gradient (specified slip): ' + display(grav, 1) + ' Pa/m')
print('Homogeneous mixture density: ' + display(hemd, 3) + ' kg/m³')
print('HEM friction gradient: ' + display(fr, 1) + ' Pa/m')
print('HEM total upward gradient: ' + display(total, 1) + ' Pa/m')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH04 | Inputs in the documented units
qual = 0.1  # Flow quality (fraction)
slip = 3  # Slip ratio (dimensionless)
mass = 100  # Mass flux (kg/(m² s))
dia = 0.05  # Internal diameter (m)

# Calculate in the stated order; retain full precision.
alpha = 1/(1+slip*0.598/958*(1-qual)/qual)  # Gas void fraction (fraction)
ug = qual*mass/(0.598*alpha)  # Gas in-situ speed (m/s)
ul = (1-qual)*mass/(958*(1-alpha))  # Liquid in-situ speed (m/s)
bulk = 0.598*alpha+958*(1-alpha)  # Bulk inventory density (kg/m³)
grav = bulk*9.81  # Gravity gradient (specified slip) (Pa/m)
hemd = 1/(qual/0.598+(1-qual)/958)  # Homogeneous mixture density (kg/m³)
fr = 0.025*mass**2/(2*dia*hemd)  # HEM friction gradient (Pa/m)
total = fr+hemd*9.81  # HEM total upward gradient (Pa/m)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Gas void fraction: ' + display(alpha, 4) + '')
print('Gas in-situ speed: ' + display(ug, 3) + ' m/s')
print('Liquid in-situ speed: ' + display(ul, 3) + ' m/s')
print('Bulk inventory density: ' + display(bulk, 3) + ' kg/m³')
print('Gravity gradient (specified slip): ' + display(grav, 1) + ' Pa/m')
print('Homogeneous mixture density: ' + display(hemd, 3) + ' kg/m³')
print('HEM friction gradient: ' + display(fr, 1) + ' Pa/m')
print('HEM total upward gradient: ' + display(total, 1) + ' Pa/m')

print()