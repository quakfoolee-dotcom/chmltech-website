from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 10  # Radius (µm)
b = 35  # Contact angle (°)
c = 72  # Tension (mN/m)

# Convert degrees for the cosine.
d = b*pi/180
print("Angle (rad)", format(d, ".7g"))

# Resolve the contact-line force along the throat.
e = c*cos(d)
print("Projected tension (mN/m)", format(e, ".7g"))

# Divide perimeter force by the throat area.
f = 2*e/a
print("Entry pressure (kPa)", format(f, ".7g"))

# Divide kPa by water specific weight in kN per cubic metre.
g = f/9.81
print("Water head (m)", format(g, ".7g"))
