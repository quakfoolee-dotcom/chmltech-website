from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.44  # Initial voidage (1)
b = 0.36  # Final voidage (1)
c = 150  # Diameter (µm)
d = 30  # Observed k (µm²)

# Separate the contribution of packing.
e = a**3/(1-a)**2
print("Initial geometry (1)", format(e, ".7g"))

# Invert the correlation using consistent lengths.
f = c**2*e/d
print("Fitted coefficient (1)", format(f, ".7g"))

# Recalculate the packing term.
g = b**3/(1-b)**2
print("Final geometry (1)", format(g, ".7g"))

# Transfer the fitted coefficient to the new state.
h = c**2*g/f
print("Final permeability (µm²)", format(h, ".7g"))
