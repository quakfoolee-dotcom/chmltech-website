from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.4  # Initial radius (µm)
b = 0.6  # Later radius (µm)
c = 10  # Elapsed (days)
d = 30  # Prediction day (days)

# Cube each radius before subtraction.
e = b**3-a**3
print("Cubic increment (µm³)", format(e, ".7g"))

# Divide by the elapsed interval.
f = e/c
print("Rate (µm³/day)", format(f, ".7g"))

# Start again from day zero.
g = a**3+f*d
print("Future cube (µm³)", format(g, ".7g"))

# Invert the cube.
h = g**(1/3)
print("Future radius (µm)", format(h, ".7g"))
