from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 1  # Radius (mm)
b = 0.12  # Film coefficient (mm/s)
c = 0.4  # Intrinsic rate (1/s)
d = 0.65  # Effectiveness (1)
e = 8  # Bulk concentration (mol/m³)

# Multiply the film coefficient by external area per particle volume.
f = 3*b/a
print("External supply constant (1/s)", format(f, ".7g"))

# Reduce the intrinsic rate by internal effectiveness.
g = c*d
print("Internal demand constant (1/s)", format(g, ".7g"))

# Balance the film concentration fall against uptake.
h = e*f/(f+g)
print("Surface concentration (mol/m³)", format(h, ".7g"))

# Use surface concentration inside the corrected pellet rate.
i = g*h
print("Observed rate (mol/(m³ s))", format(i, ".7g"))
