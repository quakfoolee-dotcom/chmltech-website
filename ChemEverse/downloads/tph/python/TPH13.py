# Kettle and thermosiphon reboilers
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH13 | Inputs in the documented units
H = 3  # Elevation span (m)
rr = 600  # Prescribed riser density (kg/m³)
K = 40  # Effective loop-loss coefficient (dimensionless)
Af = 0.02  # Flow reference area (m²)
Q = 120  # Heating duty (kW)

# Calculate in the stated order; retain full precision.
head = 9.81*H*(900-rr)  # Static driving head (Pa)
G = sqrt(2*900*head/K)  # Circulating mass flux (kg/(m²·s))
mc = G*Af  # Circulating mass rate (kg/s)
mv = Q/2000  # Vapor generation rate (kg/s)
x = mv/mc  # Outlet vapor mass fraction (dimensionless)
Rc = mc/mv  # Circulation ratio (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Static driving head: ' + display(head, 1) + ' Pa')
print('Circulating mass flux: ' + display(G, 1) + ' kg/(m²·s)')
print('Circulating mass rate: ' + display(mc, 3) + ' kg/s')
print('Vapor generation rate: ' + display(mv, 4) + ' kg/s')
print('Outlet vapor mass fraction: ' + display(x, 5) + '')
print('Circulation ratio: ' + display(Rc, 1) + '')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH13 | Inputs in the documented units
H = 1.5  # Elevation span (m)
rr = 600  # Prescribed riser density (kg/m³)
K = 40  # Effective loop-loss coefficient (dimensionless)
Af = 0.02  # Flow reference area (m²)
Q = 120  # Heating duty (kW)

# Calculate in the stated order; retain full precision.
head = 9.81*H*(900-rr)  # Static driving head (Pa)
G = sqrt(2*900*head/K)  # Circulating mass flux (kg/(m²·s))
mc = G*Af  # Circulating mass rate (kg/s)
mv = Q/2000  # Vapor generation rate (kg/s)
x = mv/mc  # Outlet vapor mass fraction (dimensionless)
Rc = mc/mv  # Circulation ratio (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Static driving head: ' + display(head, 1) + ' Pa')
print('Circulating mass flux: ' + display(G, 1) + ' kg/(m²·s)')
print('Circulating mass rate: ' + display(mc, 3) + ' kg/s')
print('Vapor generation rate: ' + display(mv, 4) + ' kg/s')
print('Outlet vapor mass fraction: ' + display(x, 5) + '')
print('Circulation ratio: ' + display(Rc, 1) + '')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH13 | Inputs in the documented units
H = 3  # Elevation span (m)
rr = 600  # Prescribed riser density (kg/m³)
K = 20  # Effective loop-loss coefficient (dimensionless)
Af = 0.02  # Flow reference area (m²)
Q = 120  # Heating duty (kW)

# Calculate in the stated order; retain full precision.
head = 9.81*H*(900-rr)  # Static driving head (Pa)
G = sqrt(2*900*head/K)  # Circulating mass flux (kg/(m²·s))
mc = G*Af  # Circulating mass rate (kg/s)
mv = Q/2000  # Vapor generation rate (kg/s)
x = mv/mc  # Outlet vapor mass fraction (dimensionless)
Rc = mc/mv  # Circulation ratio (dimensionless)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Static driving head: ' + display(head, 1) + ' Pa')
print('Circulating mass flux: ' + display(G, 1) + ' kg/(m²·s)')
print('Circulating mass rate: ' + display(mc, 3) + ' kg/s')
print('Vapor generation rate: ' + display(mv, 4) + ' kg/s')
print('Outlet vapor mass fraction: ' + display(x, 5) + '')
print('Circulation ratio: ' + display(Rc, 1) + '')

print()