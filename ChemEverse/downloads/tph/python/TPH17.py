# Static and Dynamic Instability of Boiling Channels
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH17 | Inputs in the documented units
r = 0.5  # Normalized equilibrium flow (dimensionless)
k = 3  # Source slope magnitude (kPa)
J = 50  # Reduced inertance (kPa·s)
t = 5  # Observation interval (s)

# Calculate in the stated order; retain full precision.
p = 18+10*(r-1)**3-6*(r-1)  # Equilibrium pressure demand (kPa)
sch = 30*(r-1)**2-6  # Channel differential slope (kPa)
ss = -k  # Source differential slope (kPa)
margin = sch-ss  # Restoring slope (kPa)
lam = -margin/J  # Local eigenvalue (1/s)
mult = exp(lam*t)  # Perturbation multiplier (dimensionless)
end = 0.005*mult  # Final normalized perturbation (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Equilibrium pressure demand: ' + display(p, 2) + ' kPa')
print('Channel differential slope: ' + display(sch, 2) + ' kPa')
print('Source differential slope: ' + display(ss, 2) + ' kPa')
print('Restoring slope: ' + display(margin, 2) + ' kPa')
print('Local eigenvalue: ' + display(lam, 3) + ' 1/s')
print('Perturbation multiplier: ' + display(mult, 3) + '')
print('Final normalized perturbation: ' + display(end, 4) + '')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH17 | Inputs in the documented units
r = 1  # Normalized equilibrium flow (dimensionless)
k = 3  # Source slope magnitude (kPa)
J = 50  # Reduced inertance (kPa·s)
t = 5  # Observation interval (s)

# Calculate in the stated order; retain full precision.
p = 18+10*(r-1)**3-6*(r-1)  # Equilibrium pressure demand (kPa)
sch = 30*(r-1)**2-6  # Channel differential slope (kPa)
ss = -k  # Source differential slope (kPa)
margin = sch-ss  # Restoring slope (kPa)
lam = -margin/J  # Local eigenvalue (1/s)
mult = exp(lam*t)  # Perturbation multiplier (dimensionless)
end = 0.005*mult  # Final normalized perturbation (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Equilibrium pressure demand: ' + display(p, 2) + ' kPa')
print('Channel differential slope: ' + display(sch, 2) + ' kPa')
print('Source differential slope: ' + display(ss, 2) + ' kPa')
print('Restoring slope: ' + display(margin, 2) + ' kPa')
print('Local eigenvalue: ' + display(lam, 3) + ' 1/s')
print('Perturbation multiplier: ' + display(mult, 3) + '')
print('Final normalized perturbation: ' + display(end, 4) + '')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH17 | Inputs in the documented units
r = 1  # Normalized equilibrium flow (dimensionless)
k = 8  # Source slope magnitude (kPa)
J = 50  # Reduced inertance (kPa·s)
t = 5  # Observation interval (s)

# Calculate in the stated order; retain full precision.
p = 18+10*(r-1)**3-6*(r-1)  # Equilibrium pressure demand (kPa)
sch = 30*(r-1)**2-6  # Channel differential slope (kPa)
ss = -k  # Source differential slope (kPa)
margin = sch-ss  # Restoring slope (kPa)
lam = -margin/J  # Local eigenvalue (1/s)
mult = exp(lam*t)  # Perturbation multiplier (dimensionless)
end = 0.005*mult  # Final normalized perturbation (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Equilibrium pressure demand: ' + display(p, 2) + ' kPa')
print('Channel differential slope: ' + display(sch, 2) + ' kPa')
print('Source differential slope: ' + display(ss, 2) + ' kPa')
print('Restoring slope: ' + display(margin, 2) + ' kPa')
print('Local eigenvalue: ' + display(lam, 3) + ' 1/s')
print('Perturbation multiplier: ' + display(mult, 3) + '')
print('Final normalized perturbation: ' + display(end, 4) + '')

print()