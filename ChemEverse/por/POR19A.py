from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 50  # Flow (mL/min)
b = 0.0003  # Quadratic term (kPa min²/mL²)
c = 0.3  # Reading SD (kPa)
d = 4  # Effective replicates (1)

# Multiply rate by the measured low-rate slope.
e = 0.06*a
print("Linear prediction (kPa)", format(e, ".7g"))

# Evaluate the candidate nonlinear contribution.
f = b*a**2
print("Pressure increment (kPa)", format(f, ".7g"))

# Add the two terms at the same rate.
g = e+f
print("Alternative pressure (kPa)", format(g, ".7g"))

# Reduce independent scatter by the square root of effective replication.
h = c/sqrt(d)
print("Mean standard error (kPa)", format(h, ".7g"))

# Express model separation on the mean noise scale.
i = f/h
print("Separation (standard errors)", format(i, ".7g"))
