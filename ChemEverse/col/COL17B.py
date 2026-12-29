from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 10  # Small diameter (nm)
b = 40  # Large diameter (nm)
c = 0.001  # Large number fraction (-)

# Rayleigh intensity scales as diameter to the sixth power.
d = (b/a)**6
print("Single-particle ratio (-)", format(d, ".7g"))

# Weight by the large particle fraction.
e = c*d
print("Large population intensity (relative)", format(e, ".7g"))

# Each small particle is one reference unit.
f = 1-c
print("Small population intensity (relative)", format(f, ".7g"))

# Normalize by the sum of both contributions.
g = 100*e/(e+f)
print("Large intensity share (%)", format(g, ".7g"))
