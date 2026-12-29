from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 4  # Neck radius (µm)
b = 28  # Body radius (µm)
c = 60  # Tension (mN/m)

# Evaluate the curvature at the neck.
d = 2*c/a
print("Drainage threshold (kPa)", format(d, ".7g"))

# Evaluate the same law at the body radius.
e = 2*c/b
print("Body pressure scale (kPa)", format(e, ".7g"))

# Subtract the idealized filling scale.
f = d-e
print("Pressure gap (kPa)", format(f, ".7g"))

# Divide the capillary pressures.
g = d/e
print("Scale ratio (1)", format(g, ".7g"))
