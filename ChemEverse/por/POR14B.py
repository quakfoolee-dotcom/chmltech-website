from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 12  # Outlet SD (s)
b = 5  # Inlet SD (s)
c = 3  # Detector SD (s)
d = 80  # Bed mean (s)

# Square the observed standard deviation.
e = a**2
print("Total variance (s²)", format(e, ".7g"))

# Add the two independent contributions.
f = b**2+c**2
print("External variance (s²)", format(f, ".7g"))

# Remove external variance before taking a root.
g = sqrt(e-f)
print("Bed SD (s)", format(g, ".7g"))

# Normalize by the corrected bed mean.
h = g/d
print("Relative spread (1)", format(h, ".7g"))
