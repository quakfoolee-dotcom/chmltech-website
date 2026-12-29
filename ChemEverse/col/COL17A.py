from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.5  # Lag (ms)
b = 120  # Diameter (nm)
c = 90  # Angle (°)
d = 0.8  # Intercept factor (-)

# Use half the scattering angle.
e = 4*pi*1.333/0.633*sin(c*pi/360)
print("Scattering vector (1/µm)", format(e, ".7g"))

# Use the diameter form of Stokes–Einstein.
f = 4.1164e-21*1e12/(3*pi*0.00089*b*1e-9)
print("Diffusivity (µm²/s)", format(f, ".7g"))

# Multiply diffusivity by the squared scattering vector.
g = f*e**2
print("Field decay rate (1/s)", format(g, ".7g"))

# Square the field correlation and add the normalized baseline.
h = 1+d*exp(-2*g*a/1000)
print("Intensity correlation (-)", format(h, ".7g"))
