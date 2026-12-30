# Evaporators and falling-film heat transfer
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH14 | Inputs in the documented units
F = 1.2  # Feed mass rate (kg/s)
U = 1000  # Overall heat-transfer coefficient (W/(m²·K))
A = 12  # Heat-transfer area (m²)
dt = 8  # Effective temperature difference (K)
Pw = 12  # Effective wetted perimeter (m)

# Calculate in the stated order; retain full precision.
Q = U*A*dt/1000  # Latent heat duty (kW)
V = Q/2257  # Evaporated solvent rate (kg/s)
C = F-V  # Concentrate liquid rate (kg/s)
w = 0.1*F/C  # Concentrate mass fraction (dimensionless)
Gamma = C/Pw  # Outlet film mass load (kg/(m·s))
delta = 1000*(3*0.01*Gamma/(1000**2*9.81))**(1/3)  # Nominal outlet film thickness (mm)
re = 4*Gamma/0.01  # Outlet film Reynolds number (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Latent heat duty: ' + display(Q, 2) + ' kW')
print('Evaporated solvent rate: ' + display(V, 4) + ' kg/s')
print('Concentrate liquid rate: ' + display(C, 4) + ' kg/s')
print('Concentrate mass fraction: ' + display(w, 4) + '')
print('Outlet film mass load: ' + display(Gamma, 4) + ' kg/(m·s)')
print('Nominal outlet film thickness: ' + display(delta, 3) + ' mm')
print('Outlet film Reynolds number: ' + display(re, 1) + '')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH14 | Inputs in the documented units
F = 1.2  # Feed mass rate (kg/s)
U = 1000  # Overall heat-transfer coefficient (W/(m²·K))
A = 12  # Heat-transfer area (m²)
dt = 5  # Effective temperature difference (K)
Pw = 12  # Effective wetted perimeter (m)

# Calculate in the stated order; retain full precision.
Q = U*A*dt/1000  # Latent heat duty (kW)
V = Q/2257  # Evaporated solvent rate (kg/s)
C = F-V  # Concentrate liquid rate (kg/s)
w = 0.1*F/C  # Concentrate mass fraction (dimensionless)
Gamma = C/Pw  # Outlet film mass load (kg/(m·s))
delta = 1000*(3*0.01*Gamma/(1000**2*9.81))**(1/3)  # Nominal outlet film thickness (mm)
re = 4*Gamma/0.01  # Outlet film Reynolds number (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Latent heat duty: ' + display(Q, 2) + ' kW')
print('Evaporated solvent rate: ' + display(V, 4) + ' kg/s')
print('Concentrate liquid rate: ' + display(C, 4) + ' kg/s')
print('Concentrate mass fraction: ' + display(w, 4) + '')
print('Outlet film mass load: ' + display(Gamma, 4) + ' kg/(m·s)')
print('Nominal outlet film thickness: ' + display(delta, 3) + ' mm')
print('Outlet film Reynolds number: ' + display(re, 1) + '')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH14 | Inputs in the documented units
F = 1.2  # Feed mass rate (kg/s)
U = 1000  # Overall heat-transfer coefficient (W/(m²·K))
A = 18  # Heat-transfer area (m²)
dt = 8  # Effective temperature difference (K)
Pw = 12  # Effective wetted perimeter (m)

# Calculate in the stated order; retain full precision.
Q = U*A*dt/1000  # Latent heat duty (kW)
V = Q/2257  # Evaporated solvent rate (kg/s)
C = F-V  # Concentrate liquid rate (kg/s)
w = 0.1*F/C  # Concentrate mass fraction (dimensionless)
Gamma = C/Pw  # Outlet film mass load (kg/(m·s))
delta = 1000*(3*0.01*Gamma/(1000**2*9.81))**(1/3)  # Nominal outlet film thickness (mm)
re = 4*Gamma/0.01  # Outlet film Reynolds number (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Latent heat duty: ' + display(Q, 2) + ' kW')
print('Evaporated solvent rate: ' + display(V, 4) + ' kg/s')
print('Concentrate liquid rate: ' + display(C, 4) + ' kg/s')
print('Concentrate mass fraction: ' + display(w, 4) + '')
print('Outlet film mass load: ' + display(Gamma, 4) + ' kg/(m·s)')
print('Nominal outlet film thickness: ' + display(delta, 3) + ' mm')
print('Outlet film Reynolds number: ' + display(re, 1) + '')

print()