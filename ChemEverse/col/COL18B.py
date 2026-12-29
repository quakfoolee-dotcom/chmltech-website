from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 2  # Early lag (ms)
b = 12  # Late lag (ms)
c = 0.022  # Early MSD (µm²)
d = 0.102  # Late MSD (µm²)

# Difference the data to remove a constant offset.
e = 1000*(d-c)/(b-a)
print("MSD slope (µm²/s)", format(e, ".7g"))

# Divide the slope by twice the observed dimension.
f = e/4
print("Diffusivity (µm²/s)", format(f, ".7g"))

# Extrapolate back to zero positive lag.
g = c-e*a/1000
print("Intercept (µm²)", format(g, ".7g"))

# Each of two independent positions contributes two coordinate errors.
h = 1000*sqrt(g/4)
print("Localization SD (nm)", format(h, ".7g"))
