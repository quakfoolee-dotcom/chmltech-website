from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 2  # Time (s)
b = 12  # Pore radius (µm)
c = 50  # Tension (mN/m)
d = 40  # Angle (°)
e = 2  # Viscosity (mPa s)

# Project tension along the pore.
f = cos(d*pi/180)
print("Angle factor (-)", format(f, ".7g"))

# Use the Young–Laplace pressure magnitude.
g = 2*c*f/b
print("Suction (kPa)", format(g, ".7g"))

# Balance capillary suction with Poiseuille losses and integrate.
h = b*c*f*a/(2*e)
print("Squared length (mm²)", format(h, ".7g"))

# Take the positive root for a wetting liquid.
i = sqrt(h)
print("Penetration (mm)", format(i, ".7g"))
