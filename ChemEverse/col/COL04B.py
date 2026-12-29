from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 2  # NaCl (mM)
b = 1.5  # CaCl₂ (mM)

# Count two chloride ions per calcium ion.
c = a+2*b
print("Chloride (mM)", format(c, ".7g"))

# Weight each ion concentration by squared charge.
d = (a+4*b+c)/2
print("Ionic strength (mM)", format(d, ".7g"))

# Use the initial monovalent salt concentration.
e = 0.304/sqrt(a/1000)
print("Initial length (nm)", format(e, ".7g"))

# Use total ionic strength for the mixture.
f = 0.304/sqrt(d/1000)
print("Final length (nm)", format(f, ".7g"))
