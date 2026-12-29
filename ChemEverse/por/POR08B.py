from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 1.8  # Uptake (g)
b = 1.5  # Cross-section (cm²)
c = 0.4  # Porosity (1)
d = 36  # Elapsed time (s)

# Use water density at the stated approximation.
e = a/1
print("Uptake volume (mL)", format(e, ".7g"))

# Correct for the solid fraction.
f = e/c
print("Filled bulk volume (cm³)", format(f, ".7g"))

# Divide bulk volume by cross-section.
g = f/b
print("Wetted length (cm)", format(g, ".7g"))

# Scale position by the square root of elapsed time.
h = g/sqrt(d)
print("Sorptivity of front (cm/s½)", format(h, ".7g"))
