from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 105  # Intrinsic angle (°)
b = 1.3  # Roughness ratio (-)
c = 0.6  # Solid contact fraction (-)
d = 72  # Liquid tension (mN/m)

# Convert degrees to radians before taking cosine.
e = cos(a*pi/180)
print("Intrinsic cosine (-)", format(e, ".7g"))

# Multiply by actual-to-projected area ratio for completely wetted texture.
f = acos(b*e)*180/pi
print("Wenzel angle (°)", format(f, ".7g"))

# Average the solid and gas contributions to apparent cosine.
g = acos(c*(1+e)-1)*180/pi
print("Cassie angle (°)", format(g, ".7g"))

# Use the Young–Dupré relation on the smooth reference surface.
h = d*(1+e)
print("Intrinsic adhesion work (mJ/m²)", format(h, ".7g"))
