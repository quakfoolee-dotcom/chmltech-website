from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 2  # Flow (L/min)
b = 1.5  # Gain (mmol/L)
c = 60  # Duration (min)
d = 37  # Molar volume (cm³/mol)
e = 500  # Bed (cm³)

# Use the effluent minus inlet concentration.
f = a*b
print("Released rate (mmol/min)", format(f, ".7g"))

# Integrate and convert to moles.
g = f*c/1000
print("Solid lost (mol)", format(g, ".7g"))

# Apply the solid molar volume.
h = g*d
print("New void (cm³)", format(h, ".7g"))

# Normalize new void volume by fixed bed volume.
i = 100*h/e
print("Porosity increase (points)", format(i, ".7g"))
