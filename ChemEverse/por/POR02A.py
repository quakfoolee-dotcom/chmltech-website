from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 1.4  # Dry density (g/mL)
b = 2.5  # Solid density (g/mL)
c = 200  # Plug volume (mL)

# Multiply dry density by the full envelope volume.
d = a*c
print("Dry mass (g)", format(d, ".7g"))

# Convert mass to solid volume at true density.
e = d/b
print("Solid volume (mL)", format(e, ".7g"))

# Remove the solid skeleton from the envelope.
f = c-e
print("Void volume (mL)", format(f, ".7g"))

# Close the two volume fractions on the envelope basis.
g = f/c
print("Porosity (1)", format(g, ".7g"))
