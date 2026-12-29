from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 4  # Diameter (µm)
b = 100  # Density contrast (kg/m³)
c = 2  # Viscosity (mPa s)
d = 80  # Column height (mm)

# Stokes settling uses radius.
e = a/2
print("Radius (µm)", format(e, ".7g"))

# Balance drag with the buoyant driving force.
f = 2*b*9.81*e**2*0.001/(9*c)
print("Speed (µm/s)", format(f, ".7g"))

# Convert seconds to days and micrometres to millimetres.
g = 86.4*f
print("Daily travel (mm/day)", format(g, ".7g"))

# Divide the column height by this isolated drop speed.
h = d/g
print("Transit time (days)", format(h, ".7g"))
