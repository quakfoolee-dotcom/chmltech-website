from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 80  # Repulsive amplitude (thermal units)
b = 40  # Attraction coefficient (thermal units nm)

# Apply both the zero and stationary conditions at the same gap.
c = exp(1)*b/a
print("Critical length (nm)", format(c, ".7g"))

# Invert the screening length relation.
d = 1000*(0.304/c)**2
print("Critical salt (mM)", format(d, ".7g"))

# Evaluate at one decay length.
e = a*exp(-1)
print("Repulsion at contact point of curves (thermal units)", format(e, ".7g"))

# Check that the opposing terms match.
f = b/c
print("Attraction magnitude (thermal units)", format(f, ".7g"))
