from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 2  # Time (s)
b = 8  # Radius (µm)
c = 2  # Viscosity (mPa s)
d = 60  # Tension (mN/m)

# Twice the contact angle cosine equals unity.
e = d/b
print("Suction (kPa)", format(e, ".7g"))

# Balance suction against the growing Poiseuille resistance.
f = b*d/(4*c)
print("Squared-length rate (mm²/s)", format(f, ".7g"))

# Integrate starting with negligible wetted length.
g = sqrt(f*a)
print("Distance (mm)", format(g, ".7g"))

# Differentiate the square-root trajectory at nonzero time.
h = g/(2*a)
print("Front speed (mm/s)", format(h, ".7g"))
