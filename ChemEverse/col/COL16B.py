from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 2  # Area strain amplitude (%)
b = 0.6  # Tension amplitude (mN/m)
c = 30  # Phase magnitude (°)

# Convert percent to a dimensionless strain.
d = a/100
print("Fractional strain (-)", format(d, ".7g"))

# Divide amplitudes at the same frequency.
e = b/d
print("Modulus magnitude (mN/m)", format(e, ".7g"))

# Project onto the in-phase component.
f = e*cos(c*pi/180)
print("Storage (mN/m)", format(f, ".7g"))

# Report the magnitude of the quadrature component.
g = e*sin(c*pi/180)
print("Loss magnitude (mN/m)", format(g, ".7g"))
