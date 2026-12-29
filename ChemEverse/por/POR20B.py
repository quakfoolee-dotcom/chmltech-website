from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.35  # Drain saturation (1)
b = 0.9  # Contact efficiency (1)
c = 0.5  # Product limit (g)
d = 35  # Water budget (L)

# Multiply initial solute inventory by retained fraction.
e = 80*a
print("Unwashed retained mass (g)", format(e, ".7g"))

# Use the ratio of unwashed load to permitted load.
f = log(e/c)
print("Required log removal (1)", format(f, ".7g"))

# Correct the exponent for imperfect contact.
g = f/b
print("Minimum dose (pore volumes)", format(g, ".7g"))

# Use the full pore inventory for each wash volume.
h = 8*g
print("Water required (L)", format(h, ".7g"))

# A negative result means the water constraint fails.
i = d-h
print("Budget remaining (L)", format(i, ".7g"))

# Check the full wash duration at the rated flow.
j = h/4.8
print("Required time (min)", format(j, ".7g"))
