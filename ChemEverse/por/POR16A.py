from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 1  # Radius (mm)
b = 0.15  # Rate constant (1/s)
c = 0.02  # Effective D (mm²/s)

# Scale the diffusion operator on the pellet radius.
d = a**2/c
print("Diffusion time (s)", format(d, ".7g"))

# Take the square root of the time-scale ratio.
e = sqrt(b*d)
print("Thiele modulus (1)", format(e, ".7g"))

# Evaluate the dimensionless surface gradient of the regular spherical solution.
f = e/tanh(e)-1
print("Gradient factor (1)", format(f, ".7g"))

# Normalize the inward flux by the reaction integral at uniform surface concentration.
g = 3*f/e**2
print("Effectiveness (1)", format(g, ".7g"))

# Multiply intrinsic rate constant by internal effectiveness.
h = b*g
print("Apparent rate constant (1/s)", format(h, ".7g"))
