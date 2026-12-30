# Integrated evaporator, reboiler and condenser design capstone
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH20 | Inputs in the documented units
fs = 1.2  # Feed mass rate (kg/s)
xin = 0.12  # Feed solids mass fraction (dimensionless)
xp = 0.4  # Product solids mass fraction (dimensionless)
qb = 2600  # Available reboiler duty (kW)
qc = 2200  # Available condenser duty (kW)

# Calculate in the stated order; retain full precision.
p = fs*xin/xp  # Required concentrate flow (kg/s)
ev = fs-p  # Required evaporation rate (kg/s)
qs = fs*4.0*40  # Feed sensible heating (kW)
ql = ev*2300  # Evaporation latent duty (kW)
req = qs+ql  # Total required reboiler duty (kW)
mb = qb-req  # Reboiler duty margin (kW)
mc = qc-ql  # Condenser duty margin (kW)
ach = min(ev,max(0,(qb-qs)/2300),qc/2300)  # Target-capped evaporation capacity (kg/s)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Required concentrate flow: ' + display(p, 3) + ' kg/s')
print('Required evaporation rate: ' + display(ev, 3) + ' kg/s')
print('Feed sensible heating: ' + display(qs, 1) + ' kW')
print('Evaporation latent duty: ' + display(ql, 1) + ' kW')
print('Total required reboiler duty: ' + display(req, 1) + ' kW')
print('Reboiler duty margin: ' + display(mb, 1) + ' kW')
print('Condenser duty margin: ' + display(mc, 1) + ' kW')
print('Target-capped evaporation capacity: ' + display(ach, 3) + ' kg/s')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH20 | Inputs in the documented units
fs = 1.2  # Feed mass rate (kg/s)
xin = 0.12  # Feed solids mass fraction (dimensionless)
xp = 0.4  # Product solids mass fraction (dimensionless)
qb = 1800  # Available reboiler duty (kW)
qc = 2200  # Available condenser duty (kW)

# Calculate in the stated order; retain full precision.
p = fs*xin/xp  # Required concentrate flow (kg/s)
ev = fs-p  # Required evaporation rate (kg/s)
qs = fs*4.0*40  # Feed sensible heating (kW)
ql = ev*2300  # Evaporation latent duty (kW)
req = qs+ql  # Total required reboiler duty (kW)
mb = qb-req  # Reboiler duty margin (kW)
mc = qc-ql  # Condenser duty margin (kW)
ach = min(ev,max(0,(qb-qs)/2300),qc/2300)  # Target-capped evaporation capacity (kg/s)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Required concentrate flow: ' + display(p, 3) + ' kg/s')
print('Required evaporation rate: ' + display(ev, 3) + ' kg/s')
print('Feed sensible heating: ' + display(qs, 1) + ' kW')
print('Evaporation latent duty: ' + display(ql, 1) + ' kW')
print('Total required reboiler duty: ' + display(req, 1) + ' kW')
print('Reboiler duty margin: ' + display(mb, 1) + ' kW')
print('Condenser duty margin: ' + display(mc, 1) + ' kW')
print('Target-capped evaporation capacity: ' + display(ach, 3) + ' kg/s')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH20 | Inputs in the documented units
fs = 1.2  # Feed mass rate (kg/s)
xin = 0.12  # Feed solids mass fraction (dimensionless)
xp = 0.4  # Product solids mass fraction (dimensionless)
qb = 2600  # Available reboiler duty (kW)
qc = 1500  # Available condenser duty (kW)

# Calculate in the stated order; retain full precision.
p = fs*xin/xp  # Required concentrate flow (kg/s)
ev = fs-p  # Required evaporation rate (kg/s)
qs = fs*4.0*40  # Feed sensible heating (kW)
ql = ev*2300  # Evaporation latent duty (kW)
req = qs+ql  # Total required reboiler duty (kW)
mb = qb-req  # Reboiler duty margin (kW)
mc = qc-ql  # Condenser duty margin (kW)
ach = min(ev,max(0,(qb-qs)/2300),qc/2300)  # Target-capped evaporation capacity (kg/s)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Required concentrate flow: ' + display(p, 3) + ' kg/s')
print('Required evaporation rate: ' + display(ev, 3) + ' kg/s')
print('Feed sensible heating: ' + display(qs, 1) + ' kW')
print('Evaporation latent duty: ' + display(ql, 1) + ' kW')
print('Total required reboiler duty: ' + display(req, 1) + ' kW')
print('Reboiler duty margin: ' + display(mb, 1) + ' kW')
print('Condenser duty margin: ' + display(mc, 1) + ' kW')
print('Target-capped evaporation capacity: ' + display(ach, 3) + ' kg/s')

print()