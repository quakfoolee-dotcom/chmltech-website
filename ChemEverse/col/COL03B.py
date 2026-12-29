from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 3  # Gap (nm)
b = 7  # Hamaker constant (zJ)
c = 0.04  # Overlap (µm²)
d = 6  # Noise (pN)

# Use the plane pair interaction per area.
e = b/(12*pi*a**2)
print("Energy density magnitude (mJ/m²)", format(e, ".7g"))

# Differentiate the inverse-square energy with respect to gap.
f = 2000*e/a
print("Attractive stress (kPa)", format(f, ".7g"))

# Multiply nominal pressure by uniform overlap.
g = 1000*f*c
print("Force (pN)", format(g, ".7g"))

# Scale by the RMS force noise.
h = g/d
print("Signal to noise (-)", format(h, ".7g"))
