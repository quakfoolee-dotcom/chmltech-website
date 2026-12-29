from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 60  # Radius (nm)
b = 20  # Bulk diffusivity (mm²/s)
c = 300  # Temperature (K)
d = 28  # Molar mass (g/mol)

# Convert molar mass to kilograms per mole.
e = sqrt(8*8.314*c/(pi*d*0.001))
print("Mean speed (m/s)", format(e, ".7g"))

# Multiply speed by two thirds of the radius and convert area units.
f = 2*a*e/3000
print("Knudsen D (mm²/s)", format(f, ".7g"))

# Add inverse diffusivities for this binary screening approximation.
g = b*f/(b+f)
print("Combined D (mm²/s)", format(g, ".7g"))

# Apply the geometry penalty to the combined coefficient.
h = 0.2*g
print("Effective D (mm²/s)", format(h, ".7g"))
