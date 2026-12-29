from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 5  # Surface distance (mm)
b = 1  # Tension increase (mN/m)
c = 25  # Film thickness (µm)
d = 10  # Viscosity (mPa s)

# Divide the tension rise by distance.
e = b/a
print("Marangoni stress (Pa)", format(e, ".7g"))

# Use a Newtonian tangential balance.
f = 1000*e/d
print("Shear rate (1/s)", format(f, ".7g"))

# Integrate the linear profile from the no-slip wall.
g = f*c/1000
print("Surface speed (mm/s)", format(g, ".7g"))

# Average over the film thickness.
h = g/2
print("Mean speed (mm/s)", format(h, ".7g"))
