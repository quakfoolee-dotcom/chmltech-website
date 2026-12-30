# Transient Two-Phase Thermal Modelling and CFD Verification
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH18 | Inputs in the documented units
Th = 160  # Hot bulk temperature (°C)
hh = 400  # Hot-side coefficient (W/(m² K))
hc = 800  # Cold-side coefficient (W/(m² K))
d = 2  # Wall thickness (mm)
t = 10  # Elapsed time (s)

# Calculate in the stated order; retain full precision.
ca = 3900*d  # Areal thermal capacitance (J/(m² K))
bi = (hh+hc)*d/60000  # Wall conduction screening number (dimensionless)
tau = ca/(hh+hc)  # Thermal time constant (s)
ss = (hh*Th+hc*100)/(hh+hc)  # Equilibrium wall temperature (°C)
tw = ss+(100-ss)*exp(-t/tau)  # Transient wall temperature (°C)
qin = hh*(Th-tw)/1000  # Instantaneous hot-side flux (kW/m²)
qout = hc*(tw-100)/1000  # Instantaneous cold-side flux (kW/m²)
store = qin-qout  # Instantaneous storage flux (kW/m²)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Areal thermal capacitance: ' + display(ca, 0) + ' J/(m² K)')
print('Wall conduction screening number: ' + display(bi, 3) + '')
print('Thermal time constant: ' + display(tau, 2) + ' s')
print('Equilibrium wall temperature: ' + display(ss, 2) + ' °C')
print('Transient wall temperature: ' + display(tw, 2) + ' °C')
print('Instantaneous hot-side flux: ' + display(qin, 2) + ' kW/m²')
print('Instantaneous cold-side flux: ' + display(qout, 2) + ' kW/m²')
print('Instantaneous storage flux: ' + display(store, 2) + ' kW/m²')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH18 | Inputs in the documented units
Th = 160  # Hot bulk temperature (°C)
hh = 400  # Hot-side coefficient (W/(m² K))
hc = 400  # Cold-side coefficient (W/(m² K))
d = 2  # Wall thickness (mm)
t = 10  # Elapsed time (s)

# Calculate in the stated order; retain full precision.
ca = 3900*d  # Areal thermal capacitance (J/(m² K))
bi = (hh+hc)*d/60000  # Wall conduction screening number (dimensionless)
tau = ca/(hh+hc)  # Thermal time constant (s)
ss = (hh*Th+hc*100)/(hh+hc)  # Equilibrium wall temperature (°C)
tw = ss+(100-ss)*exp(-t/tau)  # Transient wall temperature (°C)
qin = hh*(Th-tw)/1000  # Instantaneous hot-side flux (kW/m²)
qout = hc*(tw-100)/1000  # Instantaneous cold-side flux (kW/m²)
store = qin-qout  # Instantaneous storage flux (kW/m²)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Areal thermal capacitance: ' + display(ca, 0) + ' J/(m² K)')
print('Wall conduction screening number: ' + display(bi, 3) + '')
print('Thermal time constant: ' + display(tau, 2) + ' s')
print('Equilibrium wall temperature: ' + display(ss, 2) + ' °C')
print('Transient wall temperature: ' + display(tw, 2) + ' °C')
print('Instantaneous hot-side flux: ' + display(qin, 2) + ' kW/m²')
print('Instantaneous cold-side flux: ' + display(qout, 2) + ' kW/m²')
print('Instantaneous storage flux: ' + display(store, 2) + ' kW/m²')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH18 | Inputs in the documented units
Th = 160  # Hot bulk temperature (°C)
hh = 400  # Hot-side coefficient (W/(m² K))
hc = 800  # Cold-side coefficient (W/(m² K))
d = 3  # Wall thickness (mm)
t = 10  # Elapsed time (s)

# Calculate in the stated order; retain full precision.
ca = 3900*d  # Areal thermal capacitance (J/(m² K))
bi = (hh+hc)*d/60000  # Wall conduction screening number (dimensionless)
tau = ca/(hh+hc)  # Thermal time constant (s)
ss = (hh*Th+hc*100)/(hh+hc)  # Equilibrium wall temperature (°C)
tw = ss+(100-ss)*exp(-t/tau)  # Transient wall temperature (°C)
qin = hh*(Th-tw)/1000  # Instantaneous hot-side flux (kW/m²)
qout = hc*(tw-100)/1000  # Instantaneous cold-side flux (kW/m²)
store = qin-qout  # Instantaneous storage flux (kW/m²)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Areal thermal capacitance: ' + display(ca, 0) + ' J/(m² K)')
print('Wall conduction screening number: ' + display(bi, 3) + '')
print('Thermal time constant: ' + display(tau, 2) + ' s')
print('Equilibrium wall temperature: ' + display(ss, 2) + ' °C')
print('Transient wall temperature: ' + display(tw, 2) + ' °C')
print('Instantaneous hot-side flux: ' + display(qin, 2) + ' kW/m²')
print('Instantaneous cold-side flux: ' + display(qout, 2) + ' kW/m²')
print('Instantaneous storage flux: ' + display(store, 2) + ' kW/m²')

print()