# Critical heat flux, dryout and film boiling
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH08 | Inputs in the documented units
q = 450  # Imposed heat flux (kW/m²)
G = 600  # Tube mass flux (kg/(m²·s))
D = 0.02  # Tube internal diameter (m)
L = 0.6  # Heated length (m)
xi = 0.1  # Inlet equilibrium quality (dimensionless)

# Calculate in the stated order; retain full precision.
qchf = 0.131*2257*0.597**0.5*(9.81*0.0589*(958-0.597))**0.25  # Ideal pool CHF scale (kW/m²)
ratio = q/qchf  # Flux / pool CHF scale (dimensionless)
m = G*pi*D**2/4  # Tube mass flow (kg/s)
dxe = 4*q*L/(G*D*2257)  # Enthalpy rise / latent heat (dimensionless)
xe = xi+dxe  # Outlet equilibrium coordinate (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Ideal pool CHF scale: ' + display(qchf, 1) + ' kW/m²')
print('Flux / pool CHF scale: ' + display(ratio, 3) + '')
print('Tube mass flow: ' + display(m, 3) + ' kg/s')
print('Enthalpy rise / latent heat: ' + display(dxe, 3) + '')
print('Outlet equilibrium coordinate: ' + display(xe, 3) + '')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH08 | Inputs in the documented units
q = 450  # Imposed heat flux (kW/m²)
G = 300  # Tube mass flux (kg/(m²·s))
D = 0.02  # Tube internal diameter (m)
L = 0.6  # Heated length (m)
xi = 0.1  # Inlet equilibrium quality (dimensionless)

# Calculate in the stated order; retain full precision.
qchf = 0.131*2257*0.597**0.5*(9.81*0.0589*(958-0.597))**0.25  # Ideal pool CHF scale (kW/m²)
ratio = q/qchf  # Flux / pool CHF scale (dimensionless)
m = G*pi*D**2/4  # Tube mass flow (kg/s)
dxe = 4*q*L/(G*D*2257)  # Enthalpy rise / latent heat (dimensionless)
xe = xi+dxe  # Outlet equilibrium coordinate (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Ideal pool CHF scale: ' + display(qchf, 1) + ' kW/m²')
print('Flux / pool CHF scale: ' + display(ratio, 3) + '')
print('Tube mass flow: ' + display(m, 3) + ' kg/s')
print('Enthalpy rise / latent heat: ' + display(dxe, 3) + '')
print('Outlet equilibrium coordinate: ' + display(xe, 3) + '')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH08 | Inputs in the documented units
q = 1500  # Imposed heat flux (kW/m²)
G = 250  # Tube mass flux (kg/(m²·s))
D = 0.012  # Tube internal diameter (m)
L = 1  # Heated length (m)
xi = 0.3  # Inlet equilibrium quality (dimensionless)

# Calculate in the stated order; retain full precision.
qchf = 0.131*2257*0.597**0.5*(9.81*0.0589*(958-0.597))**0.25  # Ideal pool CHF scale (kW/m²)
ratio = q/qchf  # Flux / pool CHF scale (dimensionless)
m = G*pi*D**2/4  # Tube mass flow (kg/s)
dxe = 4*q*L/(G*D*2257)  # Enthalpy rise / latent heat (dimensionless)
xe = xi+dxe  # Outlet equilibrium coordinate (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Ideal pool CHF scale: ' + display(qchf, 1) + ' kW/m²')
print('Flux / pool CHF scale: ' + display(ratio, 3) + '')
print('Tube mass flow: ' + display(m, 3) + ' kg/s')
print('Enthalpy rise / latent heat: ' + display(dxe, 3) + '')
print('Outlet equilibrium coordinate: ' + display(xe, 3) + '')

print()