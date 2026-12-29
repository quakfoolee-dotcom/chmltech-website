from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 10  # Final diameter (µm)
b = 50  # Oil volume (mL)
c = 25  # Tension (mN/m)
d = 500  # Starting diameter (µm)

# Divide sphere area by sphere volume and cancel the two factors of one million.
e = 6*b/d
print("Initial area (m²)", format(e, ".7g"))

# Apply the same geometric identity after breakup.
f = 6*b/a
print("Final area (m²)", format(f, ".7g"))

# Charge only the added area at the specified tension.
g = c*0.001*(f-e)
print("Surface work (J)", format(g, ".7g"))

# Use two equal curvatures with radius equal to half the diameter.
h = 4*c/a
print("Final Laplace pressure (kPa)", format(h, ".7g"))
