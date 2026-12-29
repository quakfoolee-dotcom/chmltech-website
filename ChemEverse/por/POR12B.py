from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 200  # Lag (s)
b = 1  # Thickness (mm)
c = 0.35  # Porosity (1)
d = 1.6  # Free D (10⁻⁹ m²/s)

# Invert the ideal slab time lag.
e = 1000*b**2/(6*a)
print("Transient D (10⁻⁹ m²/s)", format(e, ".7g"))

# Reinsert the storage factor to obtain the bulk flux coefficient.
f = c*e
print("Effective D (10⁻⁹ m²/s)", format(f, ".7g"))

# Compare free and transient diffusivities without another porosity correction.
g = d/e
print("Tortuosity factor (1)", format(g, ".7g"))
