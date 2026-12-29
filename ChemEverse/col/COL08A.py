from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 120  # Elapsed time (s)
b = 10  # Initial count (10¹⁵/m³)
c = 0.1  # Attachment efficiency (-)
d = 1  # Viscosity (mPa s)

# Use the equal-sphere Brownian pair kernel with thermal energy in zJ.
e = 8*4.1145/(3*d)
print("Kernel (10⁻¹⁸ m³/s)", format(e, ".7g"))

# Each encounter involves a pair. Include the factor two and the concentration scale.
f = 2000/(b*c*e)
print("Half-life (s)", format(f, ".7g"))

# Integrate the second-order loss law.
g = b/(1+a/f)
print("Cluster count (10¹⁵/m³)", format(g, ".7g"))

# Divide conserved primary units by remaining clusters.
h = b/g
print("Mean primary units per cluster (-)", format(h, ".7g"))
