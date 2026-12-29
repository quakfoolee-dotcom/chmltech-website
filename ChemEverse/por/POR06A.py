from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 18  # Velocity (mm/s)
b = 2000  # Inertial coefficient (1/m)
c = 8000  # Permeability (µm²)

# Use superficial velocity in both terms.
d = a/1000
print("Speed (m/s)", format(d, ".7g"))

# Divide dynamic viscosity times velocity by intrinsic permeability.
e = 1e9*d/c
print("Viscous loss (Pa/m)", format(e, ".7g"))

# Multiply dynamic momentum flux by the fitted inverse length.
f = 1000*b*d**2
print("Inertial loss (Pa/m)", format(f, ".7g"))

# Add losses along the same flow path.
g = e+f
print("Total loss (Pa/m)", format(g, ".7g"))

# Normalize the quadratic term by the total measured gradient.
h = 100*f/g
print("Inertial share (%)", format(h, ".7g"))
