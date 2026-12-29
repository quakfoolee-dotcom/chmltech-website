from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.55  # Effective water saturation (1)
b = 4  # Oil viscosity (mPa s)
c = 1  # Water viscosity (mPa s)

# Square normalized water saturation.
d = a**2
print("Water relative permeability (1)", format(d, ".7g"))

# Use the complementary effective oil fraction.
e = (1-a)**2
print("Oil relative permeability (1)", format(e, ".7g"))

# Divide the water endpoint-scaled permeability by viscosity.
f = d/c
print("Water mobility factor ((mPa s)⁻¹)", format(f, ".7g"))

# Apply the same convention to oil.
g = e/b
print("Oil mobility factor ((mPa s)⁻¹)", format(g, ".7g"))

# Normalize by combined mobility for co-current flow.
h = f/(f+g)
print("Water rate fraction (1)", format(h, ".7g"))
