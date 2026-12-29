from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 80  # Flux (µm/s)
b = 4000  # Gradient (kPa/m)
c = 3  # Flux SD (%)
d = 4  # Gradient SD (%)

# Invert Darcy flow and express the result on the reporting scale.
e = 100*a/b
print("Permeability (10⁻¹⁴ m²)", format(e, ".7g"))

# Square both independent relative contributions and take the root.
f = sqrt(c**2+d**2)
print("Relative SD (%)", format(f, ".7g"))

# Return the combined uncertainty to permeability units.
g = e*f/100
print("Standard uncertainty (10⁻¹⁴ m²)", format(g, ".7g"))

# Subtract a two-sided normal half-width for this linearized estimate.
h = e-1.96*g
print("Approximate lower limit (10⁻¹⁴ m²)", format(h, ".7g"))
