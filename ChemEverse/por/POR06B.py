from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 400  # Permeability (µm²)
b = 1.5  # Effective viscosity ratio (1)
c = 300  # Channel half-gap (µm)

# Balance viscous curvature and Darcy drag.
d = sqrt(a*b)
print("Screening length (µm)", format(d, ".7g"))

# Invert the decaying wall deficit.
e = 0-log(0.05)
print("Lengths to 95% (1)", format(e, ".7g"))

# Scale the dimensionless distance.
f = d*e
print("Recovery distance (µm)", format(f, ".7g"))

# Compare the disturbed region with the available gap.
g = f/c
print("Fraction of half-gap (1)", format(g, ".7g"))
