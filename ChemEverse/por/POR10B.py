from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 12  # Top flux (mm/h)
b = 5  # Bottom flux (mm/h)
c = 6  # Step (min)
d = 40  # Cell height (mm)
e = 0.24  # Initial content (1)

# Subtract the lower outflow from upper inflow.
f = a-b
print("Net input (mm/h)", format(f, ".7g"))

# Integrate the net input in hours.
g = f*c/60
print("Stored depth (mm)", format(g, ".7g"))

# Divide water depth by the cell thickness.
h = g/d
print("Content increment (1)", format(h, ".7g"))

# Add to initial volumetric content.
i = e+h
print("Updated content (1)", format(i, ".7g"))
