from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 2  # Thickness (mm)
b = 2.5  # Tortuosity factor (1)
c = 0.4  # Porosity (1)
d = 1.5  # Free D (10⁻⁹ m²/s)

# Reduce transport by void fraction and tortuosity once.
e = c/b
print("Accessible multiplier (1)", format(e, ".7g"))

# Apply the reduction to the molecular value.
f = d*e
print("Effective D (10⁻⁹ m²/s)", format(f, ".7g"))

# Divide concentration change by thickness in metres.
g = 20000/a
print("Gradient magnitude (mol/m⁴)", format(g, ".7g"))

# Multiply by effective diffusivity and convert to micromoles.
h = f*g/1000
print("Molar flux (µmol/(m² s))", format(h, ".7g"))
