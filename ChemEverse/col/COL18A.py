from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.2  # Time step (ms)
b = 2  # Diffusivity (µm²/s)
c = 8  # Force (fN)
d = 250  # Particle radius (nm)

# Convert the coordinate variance to square nanometres.
e = sqrt(2*b*a*1000)
print("One-axis SD (nm)", format(e, ".7g"))

# Add independent variances before taking a root.
f = sqrt(2)*e
print("Planar RMS without drift (nm)", format(f, ".7g"))

# Apply the Einstein mobility and convert micrometres to nanometres.
g = b*c*a/4.1145
print("Drift per step (nm)", format(g, ".7g"))

# Compare the RMS displacement to the radius.
h = f/d
print("Resolution ratio (-)", format(h, ".7g"))
