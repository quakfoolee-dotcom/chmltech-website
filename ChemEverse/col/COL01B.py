from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 20  # Exposure (ms)
b = 1.8  # Diffusivity (µm²/s)
c = 0.32  # Pixel width (µm)

# Express time in seconds.
d = a/1000
print("Exposure (s)", format(d, ".7g"))

# Sum two independent coordinate variances.
e = 4*b*d
print("Planar mean square (µm²)", format(e, ".7g"))

# Take the positive square root.
f = sqrt(e)
print("RMS displacement (µm)", format(f, ".7g"))

# Invert the same law using the pixel width.
g = 1000*c**2/(4*b)
print("One-pixel time (ms)", format(g, ".7g"))
