from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.6  # Upstream saturation (1)
b = 0.2  # Downstream saturation (1)
c = 0.75  # Upstream fraction (1)
d = 0.05  # Downstream fraction (1)
e = 4  # Pore speed (mm/min)

# Subtract the state ahead from the state behind.
f = a-b
print("Saturation jump (1)", format(f, ".7g"))

# Keep the same ordering for both jumps.
g = c-d
print("Flow fraction jump (1)", format(g, ".7g"))

# Apply the integrated water balance.
h = e*g/f
print("Shock speed (mm/min)", format(h, ".7g"))

# Use the distance to the observation plane.
i = 500/h
print("Arrival time (min)", format(i, ".7g"))
