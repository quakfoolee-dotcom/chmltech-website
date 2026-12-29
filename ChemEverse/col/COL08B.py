from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 16  # Initial count (10¹⁵/m³)
b = 12  # Final count (10¹⁵/m³)
c = 90  # Time (s)
d = 11  # Kernel (10⁻¹⁸ m³/s)

# Linearize the constant kernel model.
e = 1/b-1/a
print("Reciprocal increment (10⁻¹⁵ m³)", format(e, ".7g"))

# Convert the slope to the fraction of successful encounters.
f = 2000*e/(c*d)
print("Efficiency (-)", format(f, ".7g"))

# Invert the efficiency.
g = 1/f
print("Stability ratio (-)", format(g, ".7g"))

# Predict a later count for independent checking.
h = 2000/(a*d*f)
print("Half-life (s)", format(h, ".7g"))
