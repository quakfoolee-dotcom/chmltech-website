from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 120  # Feed (mL/min)
b = 0.32  # Mobile porosity (1)
c = 15  # Length (cm)

# Multiply the full area by bed length. One cubic centimetre holds one millilitre.
d = 100*c
print("Bulk volume (mL)", format(d, ".7g"))

# Count only the fraction swept by this tracer.
e = b*d
print("Connected inventory (mL)", format(e, ".7g"))

# Divide delivery by the full face area.
f = a/100
print("Darcy flux (cm/min)", format(f, ".7g"))

# Contract the available flowing area by the mobile fraction.
g = f/b
print("Pore speed (cm/min)", format(g, ".7g"))

# Divide axial distance by the nominal mean axial speed.
h = c/g
print("Transit time (min)", format(h, ".7g"))
