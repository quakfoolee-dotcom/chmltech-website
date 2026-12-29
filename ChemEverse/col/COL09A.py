from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 50  # Free concentration (mg/L)
b = 0.02  # Affinity (L/mg)
c = 20  # Surface area (m²/g)
d = 0.8  # Saturation loading (mg/m²)
e = 50  # Solids (g/L)

# Balance adsorption and desorption on identical sites.
f = b*a/(1+b*a)
print("Fractional coverage (-)", format(f, ".7g"))

# Multiply by saturated loading.
g = d*f
print("Adsorbed loading (mg/m²)", format(g, ".7g"))

# Account for accessible area per litre.
h = g*c*e
print("Bound inventory (mg/L)", format(h, ".7g"))

# Add the amount left in solution on the same volume basis.
i = h+a
print("Total dose (mg/L)", format(i, ".7g"))
