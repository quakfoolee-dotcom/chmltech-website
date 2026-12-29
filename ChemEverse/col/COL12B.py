from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 40  # Core radius (nm)
b = 5  # Layer (nm)
c = 0.28  # Core fraction (-)
d = 0.64  # Packing reference (-)

# Add the layer once to the radius.
e = a+b
print("Outer radius (nm)", format(e, ".7g"))

# Cube the length ratio.
f = (e/a)**3
print("Volume multiplier (-)", format(f, ".7g"))

# Hold particle count fixed.
g = c*f
print("Effective fraction (-)", format(g, ".7g"))

# Subtract estimated occupancy from the reference.
h = d-g
print("Packing margin (-)", format(h, ".7g"))
