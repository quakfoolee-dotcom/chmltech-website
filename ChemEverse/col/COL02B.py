from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.1  # Lower concentration (mM)
b = 0.4  # Upper concentration (mM)
c = 9  # Tension drop (mN/m)
d = 298  # Temperature (K)

# Approximate the activity ratio by the concentration ratio.
e = log(b/a)
print("Log activity interval (-)", format(e, ".7g"))

# Take a secant with respect to natural log activity.
f = c*0.001/e
print("Slope magnitude (N/m)", format(f, ".7g"))

# Apply Gibbs adsorption with one independent nonionic solute.
g = f/(8.3144626*d)*1e6
print("Excess (µmol/m²)", format(g, ".7g"))

# Invert the excess number per area and convert to square nanometres.
h = 1e24/(g*6.02214076e23)
print("Area per excess molecule (nm²)", format(h, ".7g"))
