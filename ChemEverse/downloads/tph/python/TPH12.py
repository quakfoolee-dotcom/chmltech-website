# Multicomponent condensation and noncondensables
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH12 | Inputs in the documented units
yb = 0.65  # Bulk condensing-vapor mole fraction (dimensionless)
yi = 0.2  # Interface vapor mole fraction (dimensionless)
km = 0.015  # Diffusion speed (m/s)
A = 4  # Condensing area (m²)

# Calculate in the stated order; retain full precision.
ctot = 101325/(8.314*380)  # Total gas molar concentration (mol/m³)
driv = log((1-yi)/(1-yb))  # Stefan logarithmic driving force (dimensionless)
flux = km*ctot*driv  # Condensing molar flux (mol/(m²·s))
qm = flux*0.018015*2300  # Latent heat flux (kW/m²)
Qtot = qm*A  # Area latent duty (kW)
m = flux*0.018015*A  # Condensate mass rate (kg/s)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Total gas molar concentration: ' + display(ctot, 2) + ' mol/m³')
print('Stefan logarithmic driving force: ' + display(driv, 3) + '')
print('Condensing molar flux: ' + display(flux, 3) + ' mol/(m²·s)')
print('Latent heat flux: ' + display(qm, 2) + ' kW/m²')
print('Area latent duty: ' + display(Qtot, 2) + ' kW')
print('Condensate mass rate: ' + display(m, 5) + ' kg/s')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH12 | Inputs in the documented units
yb = 0.4  # Bulk condensing-vapor mole fraction (dimensionless)
yi = 0.2  # Interface vapor mole fraction (dimensionless)
km = 0.015  # Diffusion speed (m/s)
A = 4  # Condensing area (m²)

# Calculate in the stated order; retain full precision.
ctot = 101325/(8.314*380)  # Total gas molar concentration (mol/m³)
driv = log((1-yi)/(1-yb))  # Stefan logarithmic driving force (dimensionless)
flux = km*ctot*driv  # Condensing molar flux (mol/(m²·s))
qm = flux*0.018015*2300  # Latent heat flux (kW/m²)
Qtot = qm*A  # Area latent duty (kW)
m = flux*0.018015*A  # Condensate mass rate (kg/s)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Total gas molar concentration: ' + display(ctot, 2) + ' mol/m³')
print('Stefan logarithmic driving force: ' + display(driv, 3) + '')
print('Condensing molar flux: ' + display(flux, 3) + ' mol/(m²·s)')
print('Latent heat flux: ' + display(qm, 2) + ' kW/m²')
print('Area latent duty: ' + display(Qtot, 2) + ' kW')
print('Condensate mass rate: ' + display(m, 5) + ' kg/s')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH12 | Inputs in the documented units
yb = 0.4  # Bulk condensing-vapor mole fraction (dimensionless)
yi = 0.2  # Interface vapor mole fraction (dimensionless)
km = 0.03  # Diffusion speed (m/s)
A = 4  # Condensing area (m²)

# Calculate in the stated order; retain full precision.
ctot = 101325/(8.314*380)  # Total gas molar concentration (mol/m³)
driv = log((1-yi)/(1-yb))  # Stefan logarithmic driving force (dimensionless)
flux = km*ctot*driv  # Condensing molar flux (mol/(m²·s))
qm = flux*0.018015*2300  # Latent heat flux (kW/m²)
Qtot = qm*A  # Area latent duty (kW)
m = flux*0.018015*A  # Condensate mass rate (kg/s)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Total gas molar concentration: ' + display(ctot, 2) + ' mol/m³')
print('Stefan logarithmic driving force: ' + display(driv, 3) + '')
print('Condensing molar flux: ' + display(flux, 3) + ' mol/(m²·s)')
print('Latent heat flux: ' + display(qm, 2) + ' kW/m²')
print('Area latent duty: ' + display(Qtot, 2) + ' kW')
print('Condensate mass rate: ' + display(m, 5) + ' kg/s')

print()