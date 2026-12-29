from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 190  # Water gain (g)
b = 150  # Mobile tracer volume (mL)
c = 500  # Envelope volume (mL)

# Water mass numerically equals water volume in millilitres here.
d = a/c
print("Accessible fraction (1)", format(d, ".7g"))

# Normalize tracer volume on the same external basis.
e = b/c
print("Swept fraction (1)", format(e, ".7g"))

# Subtract the tracer inventory from imbibed water.
f = a-b
print("Unswept water (mL)", format(f, ".7g"))

# Use the wettable pore space as the denominator.
g = 100*f/a
print("Unswept share of water (%)", format(g, ".7g"))
