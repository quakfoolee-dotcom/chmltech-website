from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 10  # Supply (kPa)
b = 3  # Inlet conductance (nL/(s kPa))
c = 1  # Upper conductance (nL/(s kPa))
d = 4  # Lower conductance (nL/(s kPa))

# Add parallel exits.
e = c+d
print("Outlet conductance (nL/(s kPa))", format(e, ".7g"))

# Solve the inlet and outlet flow equality.
f = a*b/(b+e)
print("Pore pressure (kPa)", format(f, ".7g"))

# Multiply upper conductance by junction pressure.
g = c*f
print("Upper discharge (nL/s)", format(g, ".7g"))

# Apply the same drop to the second path.
h = d*f
print("Lower discharge (nL/s)", format(h, ".7g"))

# Compare against inlet conductance times the supply to pore pressure fall.
i = g+h
print("Total discharge (nL/s)", format(i, ".7g"))
