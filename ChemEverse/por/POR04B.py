from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 8  # Measured drop (kPa)
b = 0.5  # Rise (m)
c = 0.2  # Darcy flux (mm/s)

# Gravity opposes upward flow.
d = 9.81*b
print("Gravity term (kPa)", format(d, ".7g"))

# Only this part drives viscous loss.
e = a-d
print("Dissipative drop (kPa)", format(e, ".7g"))

# Use the tap spacing along the vertical core.
f = 1000*e/b
print("Viscous gradient (Pa/m)", format(f, ".7g"))

# Combine millimetres per second and millipascal seconds before converting square metres.
g = 1e6*c/f
print("Permeability (µm²)", format(g, ".7g"))
