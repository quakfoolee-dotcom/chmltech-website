from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.32  # Volume fraction (-)
b = 50  # Particle radius (nm)
c = 298  # Temperature (K)

# Divide the occupied fraction by sphere volume.
d = 3*a*1e9/(4*pi*b**3)
print("Number density (10¹⁸/m³)", format(d, ".7g"))

# Use independent particle translational entropy.
e = d*1.380649e-5*c
print("Ideal pressure (Pa)", format(e, ".7g"))

# Apply the hard-sphere correction.
f = (1+a+a**2-a**3)/(1-a)**3
print("Compressibility factor (-)", format(f, ".7g"))

# Multiply the ideal pressure by the compressibility factor.
g = e*f
print("Osmotic pressure (Pa)", format(g, ".7g"))
