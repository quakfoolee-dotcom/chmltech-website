# Condenser and refrigerant system design
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH15 | Inputs in the documented units
ts = 85  # Saturation temperature (°C)
ti = 25  # Coolant inlet temperature (°C)
mc = 2  # Coolant mass flow (kg/s)
ua = 6  # Overall conductance (kW/K)

# Calculate in the stated order; retain full precision.
c = mc*4.18  # Coolant heat-capacity rate (kW/K)
ntu = ua/c  # Number of transfer units (dimensionless)
eff = 1-exp(-ntu)  # Effectiveness (dimensionless)
q = eff*c*(ts-ti)  # Condenser duty (kW)
to = ti+q/c  # Coolant outlet temperature (°C)
mv = q/2300  # Condensed vapour rate (kg/s)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Coolant heat-capacity rate: ' + display(c, 2) + ' kW/K')
print('Number of transfer units: ' + display(ntu, 3) + '')
print('Effectiveness: ' + display(eff, 3) + '')
print('Condenser duty: ' + display(q, 2) + ' kW')
print('Coolant outlet temperature: ' + display(to, 2) + ' °C')
print('Condensed vapour rate: ' + display(mv, 4) + ' kg/s')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH15 | Inputs in the documented units
ts = 85  # Saturation temperature (°C)
ti = 25  # Coolant inlet temperature (°C)
mc = 1  # Coolant mass flow (kg/s)
ua = 6  # Overall conductance (kW/K)

# Calculate in the stated order; retain full precision.
c = mc*4.18  # Coolant heat-capacity rate (kW/K)
ntu = ua/c  # Number of transfer units (dimensionless)
eff = 1-exp(-ntu)  # Effectiveness (dimensionless)
q = eff*c*(ts-ti)  # Condenser duty (kW)
to = ti+q/c  # Coolant outlet temperature (°C)
mv = q/2300  # Condensed vapour rate (kg/s)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Coolant heat-capacity rate: ' + display(c, 2) + ' kW/K')
print('Number of transfer units: ' + display(ntu, 3) + '')
print('Effectiveness: ' + display(eff, 3) + '')
print('Condenser duty: ' + display(q, 2) + ' kW')
print('Coolant outlet temperature: ' + display(to, 2) + ' °C')
print('Condensed vapour rate: ' + display(mv, 4) + ' kg/s')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH15 | Inputs in the documented units
ts = 85  # Saturation temperature (°C)
ti = 25  # Coolant inlet temperature (°C)
mc = 2  # Coolant mass flow (kg/s)
ua = 3  # Overall conductance (kW/K)

# Calculate in the stated order; retain full precision.
c = mc*4.18  # Coolant heat-capacity rate (kW/K)
ntu = ua/c  # Number of transfer units (dimensionless)
eff = 1-exp(-ntu)  # Effectiveness (dimensionless)
q = eff*c*(ts-ti)  # Condenser duty (kW)
to = ti+q/c  # Coolant outlet temperature (°C)
mv = q/2300  # Condensed vapour rate (kg/s)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Coolant heat-capacity rate: ' + display(c, 2) + ' kW/K')
print('Number of transfer units: ' + display(ntu, 3) + '')
print('Effectiveness: ' + display(eff, 3) + '')
print('Condenser duty: ' + display(q, 2) + ' kW')
print('Coolant outlet temperature: ' + display(to, 2) + ' °C')
print('Condensed vapour rate: ' + display(mv, 4) + ' kg/s')

print()