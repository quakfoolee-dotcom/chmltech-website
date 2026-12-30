# Heat pipes and thermosyphon transport
# ChemEverse graduate TPH Version 8. Run with Python 3.

print('Case A')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH16 | Inputs in the documented units
q = 60  # Requested heat transport rate (W)
rc = 10  # Effective pore radius (µm)
H = 0.08  # Adverse elevation (m)
res = 60000000.0  # Total hydraulic resistance (Pa·s/kg)

# Calculate in the stated order; retain full precision.
md = q/2257000  # Required circulating mass rate (kg/s)
pc = 2*0.059/(rc*1e-6)  # Maximum capillary pressure (Pa)
ph = 958*9.81*H  # Hydrostatic penalty (Pa)
pf = res*md  # Hydraulic pressure loss (Pa)
margin = pc-ph-pf  # Capillary pressure margin (Pa)
qmax = max(0,(pc-ph)*2257000/res)  # Capillary-limited duty (W)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Required circulating mass rate: ' + display(md, 8) + ' kg/s')
print('Maximum capillary pressure: ' + display(pc, 1) + ' Pa')
print('Hydrostatic penalty: ' + display(ph, 1) + ' Pa')
print('Hydraulic pressure loss: ' + display(pf, 1) + ' Pa')
print('Capillary pressure margin: ' + display(margin, 1) + ' Pa')
print('Capillary-limited duty: ' + display(qmax, 1) + ' W')

print()
print('Case B')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH16 | Inputs in the documented units
q = 60  # Requested heat transport rate (W)
rc = 10  # Effective pore radius (µm)
H = 0.3  # Adverse elevation (m)
res = 60000000.0  # Total hydraulic resistance (Pa·s/kg)

# Calculate in the stated order; retain full precision.
md = q/2257000  # Required circulating mass rate (kg/s)
pc = 2*0.059/(rc*1e-6)  # Maximum capillary pressure (Pa)
ph = 958*9.81*H  # Hydrostatic penalty (Pa)
pf = res*md  # Hydraulic pressure loss (Pa)
margin = pc-ph-pf  # Capillary pressure margin (Pa)
qmax = max(0,(pc-ph)*2257000/res)  # Capillary-limited duty (W)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Required circulating mass rate: ' + display(md, 8) + ' kg/s')
print('Maximum capillary pressure: ' + display(pc, 1) + ' Pa')
print('Hydrostatic penalty: ' + display(ph, 1) + ' Pa')
print('Hydraulic pressure loss: ' + display(pf, 1) + ' Pa')
print('Capillary pressure margin: ' + display(margin, 1) + ' Pa')
print('Capillary-limited duty: ' + display(qmax, 1) + ' W')

print()
print('Case C')
from math import pi, exp, log, log10, sqrt, sin, cos, tan

# TPH16 | Inputs in the documented units
q = 60  # Requested heat transport rate (W)
rc = 40  # Effective pore radius (µm)
H = 0.3  # Adverse elevation (m)
res = 60000000.0  # Total hydraulic resistance (Pa·s/kg)

# Calculate in the stated order; retain full precision.
md = q/2257000  # Required circulating mass rate (kg/s)
pc = 2*0.059/(rc*1e-6)  # Maximum capillary pressure (Pa)
ph = 958*9.81*H  # Hydrostatic penalty (Pa)
pf = res*md  # Hydraulic pressure loss (Pa)
margin = pc-ph-pf  # Capillary pressure margin (Pa)
qmax = max(0,(pc-ph)*2257000/res)  # Capillary-limited duty (W)

# Display rounded results only.
def display(v, dp):
    if v != 0 and (abs(v) < 0.5*10**(-dp) or abs(v) >= 1e7):
        return format(v, ".3e")
    return format(v, f".{dp}f")
print('Required circulating mass rate: ' + display(md, 8) + ' kg/s')
print('Maximum capillary pressure: ' + display(pc, 1) + ' Pa')
print('Hydrostatic penalty: ' + display(ph, 1) + ' Pa')
print('Hydraulic pressure loss: ' + display(pf, 1) + ' Pa')
print('Capillary pressure margin: ' + display(margin, 1) + ' Pa')
print('Capillary-limited duty: ' + display(qmax, 1) + ' W')

print()