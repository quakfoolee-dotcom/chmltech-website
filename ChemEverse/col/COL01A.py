from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 100  # Radius (nm)
b = 1  # Viscosity (mPa s)
c = 1400  # Density contrast (kg/m³)
d = 298  # Temperature (K)

# Convert nanometres before using SI drag.
e = a*1e-9
print("Radius (m)", format(e, ".7g"))

# Balance thermal agitation against the Stokes friction coefficient.
f = 1.380649e-23*d/(6*pi*b*0.001*e)*1e12
print("Diffusivity (µm²/s)", format(f, ".7g"))

# Subtract buoyancy through the density contrast.
g = 2*c*9.81*e**2/(9*b*0.001)*1e6
print("Settling speed (µm/s)", format(g, ".7g"))

# Multiply speed by the radius in micrometres and divide by diffusivity.
h = g*e*1e6/f
print("Gravity Péclet number (-)", format(h, ".7g"))
