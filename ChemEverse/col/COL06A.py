from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 1  # Gap (nm)
b = 150  # Hydration amplitude (-)
c = 0.35  # Hydration length (nm)
d = 24  # Attraction coefficient (nm)

# Assume an independently fitted screening length of 3 nm.
e = 25*exp(-a/3)
print("Base repulsion (-)", format(e, ".7g"))

# Include the measured attractive coefficient.
f = e-d/a
print("Base energy (-)", format(f, ".7g"))

# Use its own much shorter decay length.
g = b*exp(-a/c)
print("Hydration term (-)", format(g, ".7g"))

# Superpose the two fitted contributions at fixed gap.
h = f+g
print("Combined energy (-)", format(h, ".7g"))
