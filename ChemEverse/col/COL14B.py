from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 120  # Radius (µm)
b = 50  # Tension (mN/m)
c = 40  # Contact angle (°)
d = 2500  # Solid density (kg/m³)

# Use equal radii and a small gap.
e = 2*pi*a*b*0.001*cos(c*pi/180)
print("Capillary force (µN)", format(e, ".7g"))

# Calculate one grain volume.
f = 4*pi*(a*1e-6)**3/3
print("Grain volume (m³)", format(f, ".7g"))

# Convert gravitational force to micronewtons.
g = f*d*9.81e6
print("Weight (µN)", format(g, ".7g"))

# Use the same units for both forces.
h = e/g
print("Force ratio (-)", format(h, ".7g"))
