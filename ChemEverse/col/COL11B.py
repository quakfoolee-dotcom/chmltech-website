from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 50  # Low-range intercept (mN/m)
b = -18  # Low-range slope (mN/m)
c = 34  # High-range intercept (mN/m)
d = -1  # High-range slope (mN/m)

# Equate the two linear fits.
e = (c-a)/(b-d)
print("Intersection log coordinate (-)", format(e, ".7g"))

# Invert the base ten transform.
f = 10**e
print("Apparent CMC (mM)", format(f, ".7g"))

# Use the first line.
g = a+b*e
print("Tension (mN/m)", format(g, ".7g"))

# Verify the same tension with the second fit.
h = c+d*e
print("Second fit (mN/m)", format(h, ".7g"))
