# Laminar film condensation
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH09 | Inputs in the documented units
L = 0.4  # Wall height (m)
W = 1  # Wall width (m)
dt = 6  # Wall subcooling (K)

# Calculate in the stated order; retain full precision.
delta = 1e6*(4*0.000315*0.675*dt*L/(965*(965-0.6)*9.81*2257000))**0.25  # Bottom film thickness (µm)
hl = 0.675/(delta*1e-6)  # Bottom heat-transfer coefficient (W/(m²·K))
hm = 4*hl/3  # Average heat-transfer coefficient (W/(m²·K))
duty = hm*L*W*dt/1000  # Condensing heat duty (kW)
m = duty/2257  # Condensate rate (kg/s)
re = 4*m/(W*0.000315)  # Outlet film Reynolds number (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Bottom film thickness: ' + display(delta, 1) + ' µm')
print('Bottom heat-transfer coefficient: ' + display(hl, 0) + ' W/(m²·K)')
print('Average heat-transfer coefficient: ' + display(hm, 0) + ' W/(m²·K)')
print('Condensing heat duty: ' + display(duty, 2) + ' kW')
print('Condensate rate: ' + display(m, 5) + ' kg/s')
print('Outlet film Reynolds number: ' + display(re, 0) + '')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH09 | Inputs in the documented units
L = 0.8  # Wall height (m)
W = 1  # Wall width (m)
dt = 6  # Wall subcooling (K)

# Calculate in the stated order; retain full precision.
delta = 1e6*(4*0.000315*0.675*dt*L/(965*(965-0.6)*9.81*2257000))**0.25  # Bottom film thickness (µm)
hl = 0.675/(delta*1e-6)  # Bottom heat-transfer coefficient (W/(m²·K))
hm = 4*hl/3  # Average heat-transfer coefficient (W/(m²·K))
duty = hm*L*W*dt/1000  # Condensing heat duty (kW)
m = duty/2257  # Condensate rate (kg/s)
re = 4*m/(W*0.000315)  # Outlet film Reynolds number (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Bottom film thickness: ' + display(delta, 1) + ' µm')
print('Bottom heat-transfer coefficient: ' + display(hl, 0) + ' W/(m²·K)')
print('Average heat-transfer coefficient: ' + display(hm, 0) + ' W/(m²·K)')
print('Condensing heat duty: ' + display(duty, 2) + ' kW')
print('Condensate rate: ' + display(m, 5) + ' kg/s')
print('Outlet film Reynolds number: ' + display(re, 0) + '')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH09 | Inputs in the documented units
L = 0.4  # Wall height (m)
W = 2  # Wall width (m)
dt = 6  # Wall subcooling (K)

# Calculate in the stated order; retain full precision.
delta = 1e6*(4*0.000315*0.675*dt*L/(965*(965-0.6)*9.81*2257000))**0.25  # Bottom film thickness (µm)
hl = 0.675/(delta*1e-6)  # Bottom heat-transfer coefficient (W/(m²·K))
hm = 4*hl/3  # Average heat-transfer coefficient (W/(m²·K))
duty = hm*L*W*dt/1000  # Condensing heat duty (kW)
m = duty/2257  # Condensate rate (kg/s)
re = 4*m/(W*0.000315)  # Outlet film Reynolds number (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Bottom film thickness: ' + display(delta, 1) + ' µm')
print('Bottom heat-transfer coefficient: ' + display(hl, 0) + ' W/(m²·K)')
print('Average heat-transfer coefficient: ' + display(hm, 0) + ' W/(m²·K)')
print('Condensing heat duty: ' + display(duty, 2) + ' kW')
print('Condensate rate: ' + display(m, 5) + ' kg/s')
print('Outlet film Reynolds number: ' + display(re, 0) + '')

print()