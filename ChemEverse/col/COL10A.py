from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 5  # Surface gap (nm)
b = 100  # Colloid radius (nm)
c = 12  # Exclusion thickness (nm)
d = 120  # Osmotic pressure (Pa)

# Add the nonpenetrating layer to the particle radius.
e = b+c
print("Exclusion radius (nm)", format(e, ".7g"))

# Add physical diameters and the surface gap.
f = 2*b+a
print("Centre distance (nm)", format(f, ".7g"))

# Clip negative lens heights once the shells separate.
g = pi*(4*e+f)*max(0,2*e-f)**2/12
print("Overlap volume (nm³)", format(g, ".7g"))

# Multiply the recovered volume by negative osmotic pressure and divide by thermal energy.
h = -d*g*1e-6/4.1145
print("Depletion energy (thermal units)", format(h, ".7g"))
