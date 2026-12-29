from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 40  # Wide population (thousands)
b = 200  # Small population (thousands)
c = 3  # Radius ratio (1)

# Use the volume of one small cylinder as the reference.
d = a*c**2
print("Relative wide volume (thousands)", format(d, ".7g"))

# Normalize by the sum of both families.
e = 100*d/(b+d)
print("Wide volume share (%)", format(e, ".7g"))

# Side area grows in proportion to radius at equal length.
f = a*c
print("Relative wide area (thousands)", format(f, ".7g"))

# Leave the open ends out of both areas.
g = 100*f/(b+f)
print("Wide area share (%)", format(g, ".7g"))
