from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.06  # Deposited fraction (1)
b = 0.4  # Initial porosity (1)
c = 2  # Clean flow (L/min)

# Convert occupied void directly into lost pore volume.
d = b-a
print("Final porosity (1)", format(d, ".7g"))

# Compare the cubic void factors.
e = (d/b)**3
print("Void correction (1)", format(e, ".7g"))

# Compare squared solid fractions in the inverse order.
f = ((1-b)/(1-d))**2
print("Solid correction (1)", format(f, ".7g"))

# Combine the two corrections at constant specific grain scale.
g = e*f
print("Intrinsic permeability ratio (1)", format(g, ".7g"))

# At fixed gradient Darcy flow scales with permeability.
h = c*g
print("Remaining flow (L/min)", format(h, ".7g"))
