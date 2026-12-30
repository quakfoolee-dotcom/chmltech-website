# Saturated Flow Boiling in Channels and Tubes
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH07 | Inputs in the documented units
qf = 25  # Wall heat flux (kW/m²)
G = 300  # Total mass flux (kg/(m² s))
D = 0.03  # Tube inside diameter (m)
L = 2  # Heated length (m)
xi = 0.04  # Inlet quality (fraction)

# Calculate in the stated order; retain full precision.
md = G*pi*D**2/4  # Total mass flow (kg/s)
qt = qf*pi*D*L  # Heat duty (kW)
bo = qf/(G*2257)  # Boiling number (dimensionless)
xo = xi+qt/(md*2257)  # Outlet quality (fraction)
xm = (xi+xo)/2  # Midpoint quality (fraction)
rel = G*(1-xm)*D/0.000282  # Liquid-phase reference Reynolds number (dimensionless)
hl = 0.023*0.679/D*rel**0.8*(4217*0.000282/0.679)**0.4/1000  # Liquid-phase reference coefficient (kW/(m² K))
htp = 1.5*hl+0.5*5  # Illustrative local coefficient (kW/(m² K))
dtw = qf/htp  # Midpoint wall superheat (K)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Total mass flow: ' + display(md, 4) + ' kg/s')
print('Heat duty: ' + display(qt, 2) + ' kW')
print('Boiling number: ' + display(bo, 6) + '')
print('Outlet quality: ' + display(xo, 4) + '')
print('Midpoint quality: ' + display(xm, 4) + '')
print('Liquid-phase reference Reynolds number: ' + display(rel, 0) + '')
print('Liquid-phase reference coefficient: ' + display(hl, 3) + ' kW/(m² K)')
print('Illustrative local coefficient: ' + display(htp, 3) + ' kW/(m² K)')
print('Midpoint wall superheat: ' + display(dtw, 2) + ' K')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH07 | Inputs in the documented units
qf = 60  # Wall heat flux (kW/m²)
G = 300  # Total mass flux (kg/(m² s))
D = 0.03  # Tube inside diameter (m)
L = 2  # Heated length (m)
xi = 0.04  # Inlet quality (fraction)

# Calculate in the stated order; retain full precision.
md = G*pi*D**2/4  # Total mass flow (kg/s)
qt = qf*pi*D*L  # Heat duty (kW)
bo = qf/(G*2257)  # Boiling number (dimensionless)
xo = xi+qt/(md*2257)  # Outlet quality (fraction)
xm = (xi+xo)/2  # Midpoint quality (fraction)
rel = G*(1-xm)*D/0.000282  # Liquid-phase reference Reynolds number (dimensionless)
hl = 0.023*0.679/D*rel**0.8*(4217*0.000282/0.679)**0.4/1000  # Liquid-phase reference coefficient (kW/(m² K))
htp = 1.5*hl+0.5*5  # Illustrative local coefficient (kW/(m² K))
dtw = qf/htp  # Midpoint wall superheat (K)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Total mass flow: ' + display(md, 4) + ' kg/s')
print('Heat duty: ' + display(qt, 2) + ' kW')
print('Boiling number: ' + display(bo, 6) + '')
print('Outlet quality: ' + display(xo, 4) + '')
print('Midpoint quality: ' + display(xm, 4) + '')
print('Liquid-phase reference Reynolds number: ' + display(rel, 0) + '')
print('Liquid-phase reference coefficient: ' + display(hl, 3) + ' kW/(m² K)')
print('Illustrative local coefficient: ' + display(htp, 3) + ' kW/(m² K)')
print('Midpoint wall superheat: ' + display(dtw, 2) + ' K')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH07 | Inputs in the documented units
qf = 60  # Wall heat flux (kW/m²)
G = 450  # Total mass flux (kg/(m² s))
D = 0.03  # Tube inside diameter (m)
L = 2  # Heated length (m)
xi = 0.04  # Inlet quality (fraction)

# Calculate in the stated order; retain full precision.
md = G*pi*D**2/4  # Total mass flow (kg/s)
qt = qf*pi*D*L  # Heat duty (kW)
bo = qf/(G*2257)  # Boiling number (dimensionless)
xo = xi+qt/(md*2257)  # Outlet quality (fraction)
xm = (xi+xo)/2  # Midpoint quality (fraction)
rel = G*(1-xm)*D/0.000282  # Liquid-phase reference Reynolds number (dimensionless)
hl = 0.023*0.679/D*rel**0.8*(4217*0.000282/0.679)**0.4/1000  # Liquid-phase reference coefficient (kW/(m² K))
htp = 1.5*hl+0.5*5  # Illustrative local coefficient (kW/(m² K))
dtw = qf/htp  # Midpoint wall superheat (K)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Total mass flow: ' + display(md, 4) + ' kg/s')
print('Heat duty: ' + display(qt, 2) + ' kW')
print('Boiling number: ' + display(bo, 6) + '')
print('Outlet quality: ' + display(xo, 4) + '')
print('Midpoint quality: ' + display(xm, 4) + '')
print('Liquid-phase reference Reynolds number: ' + display(rel, 0) + '')
print('Liquid-phase reference coefficient: ' + display(hl, 3) + ' kW/(m² K)')
print('Illustrative local coefficient: ' + display(htp, 3) + ' kW/(m² K)')
print('Midpoint wall superheat: ' + display(dtw, 2) + ' K')

print()