from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 1.2  # Loading (mg/m²)
b = 50  # Molar mass (kg/mol)
c = 8  # Coil radius (nm)

# Convert mass per area to number per square nanometre.
d = a*1e-6/b*6.02214076e23/1e18
print("Chain density (nm⁻²)", format(d, ".7g"))

# Approximate an evenly spaced square array.
e = 1/sqrt(d)
print("Anchor spacing (nm)", format(e, ".7g"))

# Compare coil diameter to spacing.
f = 2*c/e
print("Overlap ratio (-)", format(f, ".7g"))
