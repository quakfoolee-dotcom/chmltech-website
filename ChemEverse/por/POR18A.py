from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 7  # First radius (µm)
b = 3  # Drop (kPa)
c = 1  # Throat length (mm)
d = 1  # Viscosity (mPa s)

# Use Poiseuille flow for a single reference throat with the supplied unit conversions.
e = pi*10**4/(8*c*d*1000)
print("Reference conductance (nL/(s kPa))", format(e, ".7g"))

# Sum the two resistances relative to one reference throat and invert.
f = 1/(1+(10/a)**4)
print("Series factor (1)", format(f, ".7g"))

# Apply the full pressure drop across both throats in series.
g = e*f*b
print("Branch A (nL/s)", format(g, ".7g"))

# Equal series throats each carry half the total drop.
h = e*b/2
print("Branch B (nL/s)", format(h, ".7g"))

# Add the parallel branch flows at the outlet.
i = g+h
print("Network flow (nL/s)", format(i, ".7g"))
