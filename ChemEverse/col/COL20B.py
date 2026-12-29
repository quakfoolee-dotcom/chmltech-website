from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 800  # Diameter (nm)
b = 20  # Thickness (nm)
c = 2400  # Density (kg/m³)
d = 100  # Dry throughput (kg/h)
e = 0.3  # Adsorbed loading (mg/m²)

# Cancel disk cross-section between area and mass.
f = 2e6/(b*c)
print("Face area per mass (m²/g)", format(f, ".7g"))

# Divide perimeter times thickness by mass.
g = 4e6/(a*c)
print("Edge area per mass (m²/g)", format(g, ".7g"))

# Convert dry mass to grams per hour.
h = 1000*d*(f+g)
print("Total area rate (m²/h)", format(h, ".7g"))

# Apply the loading to all exposed surface.
i = h*e/1e6
print("Bound polymer (kg/h)", format(i, ".7g"))

# Normalize by dry mineral mass.
j = 100*i/d
print("Bound dose (%)", format(j, ".7g"))
