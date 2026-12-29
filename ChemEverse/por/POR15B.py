from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.42  # Porosity (1)
b = 0.6  # Fluid conductivity (W/(m K))
c = 3  # Solid conductivity (W/(m K))

# Weight the two conductivities by area fraction.
d = a*b+(1-a)*c
print("Parallel bound (W/(m K))", format(d, ".7g"))

# Weight reciprocal conductivity by thickness.
e = a/b+(1-a)/c
print("Layer resistance factor (m K/W)", format(e, ".7g"))

# Invert the total normalized resistance.
f = 1/e
print("Series bound (W/(m K))", format(f, ".7g"))

# Show the spread allowed by structure.
g = d/f
print("Bound ratio (1)", format(g, ".7g"))
