from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 4  # Cube edge (mm)
b = 0.2  # Cell length (mm)
c = 0.38  # Void probability (1)

# Measure support in correlation lengths.
d = a/b
print("Cells along edge (1)", format(d, ".7g"))

# Cube the ratio for isotropic independent blocks.
e = d**3
print("Effective count (1)", format(e, ".7g"))

# A cell indicator is one in the void and zero in solid.
f = c*(1-c)
print("Single-cell variance (1)", format(f, ".7g"))

# Divide variance by effective count and report percentage points.
g = 100*sqrt(f/e)
print("Standard error (points)", format(g, ".7g"))

# Use the normal approximation only for many occupied and empty cells.
h = 1.96*g
print("Approximate 95% half-width (points)", format(h, ".7g"))
