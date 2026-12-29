from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.5  # Darcy flux (mm/s)
b = 0.38  # Porosity (1)
c = 300  # Travel distance (mm)

# Count water only in pores.
d = 4.18*b
print("Liquid storage (MJ/(m³ K))", format(d, ".7g"))

# Heat the stationary skeleton too.
e = 2.1*(1-b)
print("Solid storage (MJ/(m³ K))", format(e, ".7g"))

# Add parallel contributions per bed volume.
f = d+e
print("Bulk storage (MJ/(m³ K))", format(f, ".7g"))

# Divide advective capacity flux by bulk capacity.
g = 4.18*a/f
print("Wave speed (mm/s)", format(g, ".7g"))

# Use the thermal wave velocity for the specified travel distance.
h = c/g
print("Arrival (s)", format(h, ".7g"))
