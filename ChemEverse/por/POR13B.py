from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 4  # Pressure (bar abs)
b = 22  # Bulk D at 1 bar (mm²/s)
c = 16  # Knudsen D (mm²/s)

# Use absolute pressure in the dilute-gas scaling.
d = b/a
print("Bulk D (mm²/s)", format(d, ".7g"))

# Invert the pressure-independent coefficient.
e = 1/c
print("Wall resistance (s/mm²)", format(e, ".7g"))

# Use the corrected molecular value.
f = 1/d
print("Bulk resistance (s/mm²)", format(f, ".7g"))

# Divide wall resistance by total resistance.
g = 100*e/(e+f)
print("Wall share (%)", format(g, ".7g"))
