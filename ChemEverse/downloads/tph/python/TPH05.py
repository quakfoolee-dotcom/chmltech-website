# Pool Boiling & the Boiling Curve
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH05 | Inputs in the documented units
dt = 20  # Wall superheat (K)
area = 0.15  # Heated area (m²)

# Calculate in the stated order; retain full precision.
mn = log(1000)/log(6)  # Nucleate branch log slope (dimensionless)
mt = log(25/1000)/log(6)  # Transition branch log slope (dimensionless)
mf = log(65/25)/log(500/180)  # Film branch log slope (dimensionless)
qf = 0.2*min(dt,5)*(max(5,min(dt,30))/5)**mn*(max(30,min(dt,180))/30)**mt*(max(dt,180)/180)**mf  # Schematic heat flux (kW/m²)
htc = qf/dt  # Effective coefficient (kW/(m² K))
qtot = qf*area  # Schematic heat duty (kW)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Nucleate branch log slope: ' + display(mn, 3) + '')
print('Transition branch log slope: ' + display(mt, 3) + '')
print('Film branch log slope: ' + display(mf, 3) + '')
print('Schematic heat flux: ' + display(qf, 2) + ' kW/m²')
print('Effective coefficient: ' + display(htc, 3) + ' kW/(m² K)')
print('Schematic heat duty: ' + display(qtot, 2) + ' kW')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH05 | Inputs in the documented units
dt = 90  # Wall superheat (K)
area = 0.15  # Heated area (m²)

# Calculate in the stated order; retain full precision.
mn = log(1000)/log(6)  # Nucleate branch log slope (dimensionless)
mt = log(25/1000)/log(6)  # Transition branch log slope (dimensionless)
mf = log(65/25)/log(500/180)  # Film branch log slope (dimensionless)
qf = 0.2*min(dt,5)*(max(5,min(dt,30))/5)**mn*(max(30,min(dt,180))/30)**mt*(max(dt,180)/180)**mf  # Schematic heat flux (kW/m²)
htc = qf/dt  # Effective coefficient (kW/(m² K))
qtot = qf*area  # Schematic heat duty (kW)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Nucleate branch log slope: ' + display(mn, 3) + '')
print('Transition branch log slope: ' + display(mt, 3) + '')
print('Film branch log slope: ' + display(mf, 3) + '')
print('Schematic heat flux: ' + display(qf, 2) + ' kW/m²')
print('Effective coefficient: ' + display(htc, 3) + ' kW/(m² K)')
print('Schematic heat duty: ' + display(qtot, 2) + ' kW')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH05 | Inputs in the documented units
dt = 300  # Wall superheat (K)
area = 0.15  # Heated area (m²)

# Calculate in the stated order; retain full precision.
mn = log(1000)/log(6)  # Nucleate branch log slope (dimensionless)
mt = log(25/1000)/log(6)  # Transition branch log slope (dimensionless)
mf = log(65/25)/log(500/180)  # Film branch log slope (dimensionless)
qf = 0.2*min(dt,5)*(max(5,min(dt,30))/5)**mn*(max(30,min(dt,180))/30)**mt*(max(dt,180)/180)**mf  # Schematic heat flux (kW/m²)
htc = qf/dt  # Effective coefficient (kW/(m² K))
qtot = qf*area  # Schematic heat duty (kW)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Nucleate branch log slope: ' + display(mn, 3) + '')
print('Transition branch log slope: ' + display(mt, 3) + '')
print('Film branch log slope: ' + display(mf, 3) + '')
print('Schematic heat flux: ' + display(qf, 2) + ' kW/m²')
print('Effective coefficient: ' + display(htc, 3) + ' kW/(m² K)')
print('Schematic heat duty: ' + display(qtot, 2) + ' kW')

print()