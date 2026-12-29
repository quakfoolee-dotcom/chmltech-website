from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 100  # Time (s)
b = 2  # Dispersivity (mm)
c = 0.6  # Pore velocity (mm/s)

# Dispersivity multiplies pore speed.
d = b*c
print("Mechanical D (mm²/s)", format(d, ".7g"))

# Add the effective molecular contribution.
e = d+0.001
print("Total D (mm²/s)", format(e, ".7g"))

# Translate with pore velocity.
f = c*a
print("Centroid (mm)", format(f, ".7g"))

# Integrate the one-dimensional variance growth.
g = 2*e*a
print("Variance (mm²)", format(g, ".7g"))

# Report one spatial standard deviation.
h = sqrt(g)
print("Pulse width (mm)", format(h, ".7g"))
