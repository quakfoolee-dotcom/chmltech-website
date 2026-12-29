from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 5  # Distance (nm)
b = 5  # Ionic strength (mM)
c = 70  # Wall potential (mV)

# Convert millimolar to molar concentration in the water approximation.
d = 0.304/sqrt(b/1000)
print("Debye length (nm)", format(d, ".7g"))

# Count how many screening lengths separate wall and probe.
e = exp(-a/d)
print("Attenuation (-)", format(e, ".7g"))

# Use exponential decay of the wall potential.
f = c*e
print("Linear potential (mV)", format(f, ".7g"))

# Propagate the transformed potential and invert it using four thermal voltages.
g = 102.77*atanh(tanh(c/102.77)*e)
print("Nonlinear potential (mV)", format(g, ".7g"))
