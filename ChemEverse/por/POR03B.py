from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.3  # Tight fraction (1)
b = 0.1  # Tight permeability (µm²)
c = 4  # Open permeability (µm²)

# Close the layer volume balance.
d = 1-a
print("Open fraction (1)", format(d, ".7g"))

# Equal gradients drive separate fluxes.
e = a*b+d*c
print("Parallel permeability (µm²)", format(e, ".7g"))

# At equal flux the pressure drops add.
f = a/b+d/c
print("Normal resistance (µm⁻²)", format(f, ".7g"))

# Invert the thickness-weighted resistance.
g = 1/f
print("Normal permeability (µm²)", format(g, ".7g"))

# Compare the two principal directions.
h = e/g
print("Anisotropy ratio (1)", format(h, ".7g"))
