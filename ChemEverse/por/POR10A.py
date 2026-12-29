from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.6  # Suction (m)
b = 1.8  # Inverse head (1/m)
c = 36  # Saturated conductivity (mm/h)

# Normalize suction by the characteristic head.
d = a*b
print("Scaled suction (1)", format(d, ".7g"))

# Apply the retention curve for the stated exponents.
e = 1/sqrt(1+d**2)
print("Effective saturation (1)", format(e, ".7g"))

# Evaluate the connected-pore correction.
f = 1-sqrt(1-e**2)
print("Capillary factor (1)", format(f, ".7g"))

# Include connectivity and the squared correction.
g = sqrt(e)*f**2
print("Relative conductivity (1)", format(g, ".7g"))

# At a unit gradient the Darcy flux equals the conductivity numerically.
h = c*g
print("Flux magnitude (mm/h)", format(h, ".7g"))
