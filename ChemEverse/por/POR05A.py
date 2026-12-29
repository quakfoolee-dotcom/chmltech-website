from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 180  # Grain diameter (µm)
b = 0.4  # Porosity (1)
c = 0.5  # Velocity (mm/s)
d = 20  # Depth (cm)

# Reserve volume occupied by spheres.
e = 1-b
print("Solid fraction (1)", format(e, ".7g"))

# Multiply sphere surface per solid volume by solids fraction.
f = 6*e*1e6/a
print("Surface per bulk volume (1/m)", format(f, ".7g"))

# Use micrometres consistently in the size factor.
g = a**2*b**3/(180*e**2)
print("Permeability (µm²)", format(g, ".7g"))

# Convert velocity and length to SI before applying Darcy flow.
h = 10*c*d/g
print("Pressure loss (kPa)", format(h, ".7g"))
