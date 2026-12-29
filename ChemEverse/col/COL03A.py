from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 2  # Gap (nm)
b = 250  # Radius (nm)
c = 8  # Hamaker constant (zJ)
d = 298  # Temperature (K)

# The radius-to-gap ratio is dimensionless.
e = c*b/(12*a)
print("Energy magnitude (zJ)", format(e, ".7g"))

# Convert Boltzmann energy to zeptojoules.
f = 0.01380649*d
print("Thermal energy (zJ)", format(f, ".7g"))

# Measure the well depth against thermal fluctuations.
g = e/f
print("Attraction (thermal units)", format(g, ".7g"))

# Differentiate the inverse-gap energy. A zeptojoule per nanometre equals a piconewton.
h = e/a
print("Force magnitude (pN)", format(h, ".7g"))
