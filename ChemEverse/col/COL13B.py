from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 100  # Advancing angle (°)
b = 70  # Receding angle (°)
c = 3  # Footprint width (mm)
d = 30  # Volume (µL)
e = 72  # Tension (mN/m)

# The receding side has the larger cosine.
f = cos(b*pi/180)-cos(a*pi/180)
print("Cosine difference (-)", format(f, ".7g"))

# Combine tension and projected width.
g = c*e*f
print("Retention force (µN)", format(g, ".7g"))

# One microlitre of water has a mass of one milligram.
h = 9.81*d
print("Drop weight (µN)", format(h, ".7g"))

# Resolve weight along the incline and invert.
i = asin(g/h)*180/pi
print("Critical angle (°)", format(i, ".7g"))
