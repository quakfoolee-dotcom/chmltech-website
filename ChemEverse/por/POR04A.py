from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 80  # Pressure drop (kPa)
b = 2  # Permeability (10⁻¹⁴ m²)
c = 20  # Thickness (mm)
d = 1  # Viscosity (mPa s)

# Convert pressure to pascals and distance to metres.
e = a*1e6/c
print("Gradient (Pa/m)", format(e, ".7g"))

# Divide permeability by viscosity in SI units.
f = b*1e-11/d
print("Mobility (m²/(Pa s))", format(f, ".7g"))

# Compute forward volume flow per total area.
g = e*f*1e6
print("Flux (µm/s)", format(g, ".7g"))

# For one square metre convert micrometres per second to litres per minute.
h = g*0.06
print("Flow (L/min)", format(h, ".7g"))

# At one square metre each millimetre contains 0.4 litres of pores.
i = 0.4*c/h
print("Pore time (min)", format(i, ".7g"))
