# Nucleate Pool Boiling Heat Transfer
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH06 | Inputs in the documented units
dt = 5  # Wall superheat (K)
csf = 0.013  # Surface–fluid coefficient (dimensionless)
area = 0.1  # Heated area (m²)

# Calculate in the stated order; retain full precision.
lc = 1000*sqrt(0.059/(9.81*(958-0.598)))  # Capillary length (mm)
pr = 4217*0.000282/0.679  # Liquid Prandtl number (dimensionless)
kq = 0.000282*2257000/lc  # Capillary flux scale (kW/m²)
theta = 4217*dt/(csf*2257000*pr)  # Thermal group (dimensionless)
qf = kq*theta**3  # Nucleate heat flux (kW/m²)
htc = qf/dt  # Effective boiling coefficient (kW/(m² K))
qtot = qf*area  # Heat duty (kW)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Capillary length: ' + display(lc, 3) + ' mm')
print('Liquid Prandtl number: ' + display(pr, 3) + '')
print('Capillary flux scale: ' + display(kq, 2) + ' kW/m²')
print('Thermal group: ' + display(theta, 4) + '')
print('Nucleate heat flux: ' + display(qf, 2) + ' kW/m²')
print('Effective boiling coefficient: ' + display(htc, 3) + ' kW/(m² K)')
print('Heat duty: ' + display(qtot, 2) + ' kW')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH06 | Inputs in the documented units
dt = 10  # Wall superheat (K)
csf = 0.013  # Surface–fluid coefficient (dimensionless)
area = 0.1  # Heated area (m²)

# Calculate in the stated order; retain full precision.
lc = 1000*sqrt(0.059/(9.81*(958-0.598)))  # Capillary length (mm)
pr = 4217*0.000282/0.679  # Liquid Prandtl number (dimensionless)
kq = 0.000282*2257000/lc  # Capillary flux scale (kW/m²)
theta = 4217*dt/(csf*2257000*pr)  # Thermal group (dimensionless)
qf = kq*theta**3  # Nucleate heat flux (kW/m²)
htc = qf/dt  # Effective boiling coefficient (kW/(m² K))
qtot = qf*area  # Heat duty (kW)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Capillary length: ' + display(lc, 3) + ' mm')
print('Liquid Prandtl number: ' + display(pr, 3) + '')
print('Capillary flux scale: ' + display(kq, 2) + ' kW/m²')
print('Thermal group: ' + display(theta, 4) + '')
print('Nucleate heat flux: ' + display(qf, 2) + ' kW/m²')
print('Effective boiling coefficient: ' + display(htc, 3) + ' kW/(m² K)')
print('Heat duty: ' + display(qtot, 2) + ' kW')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH06 | Inputs in the documented units
dt = 10  # Wall superheat (K)
csf = 0.017  # Surface–fluid coefficient (dimensionless)
area = 0.1  # Heated area (m²)

# Calculate in the stated order; retain full precision.
lc = 1000*sqrt(0.059/(9.81*(958-0.598)))  # Capillary length (mm)
pr = 4217*0.000282/0.679  # Liquid Prandtl number (dimensionless)
kq = 0.000282*2257000/lc  # Capillary flux scale (kW/m²)
theta = 4217*dt/(csf*2257000*pr)  # Thermal group (dimensionless)
qf = kq*theta**3  # Nucleate heat flux (kW/m²)
htc = qf/dt  # Effective boiling coefficient (kW/(m² K))
qtot = qf*area  # Heat duty (kW)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Capillary length: ' + display(lc, 3) + ' mm')
print('Liquid Prandtl number: ' + display(pr, 3) + '')
print('Capillary flux scale: ' + display(kq, 2) + ' kW/m²')
print('Thermal group: ' + display(theta, 4) + '')
print('Nucleate heat flux: ' + display(qf, 2) + ' kW/m²')
print('Effective boiling coefficient: ' + display(htc, 3) + ' kW/(m² K)')
print('Heat duty: ' + display(qtot, 2) + ' kW')

print()