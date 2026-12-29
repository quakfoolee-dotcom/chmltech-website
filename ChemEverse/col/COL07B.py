from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = -14  # Positive field drift (µm/s)
b = 20  # Negative field drift (µm/s)
c = 10  # Field magnitude (V/cm)

# Average to cancel the odd field response.
d = (a+b)/2
print("Background flow (µm/s)", format(d, ".7g"))

# Subtract the common background.
e = (a-b)/2
print("Electrophoretic drift (µm/s)", format(e, ".7g"))

# Divide by field using the scaled units.
f = e/c
print("Mobility (10⁻⁸ m²/V s)", format(f, ".7g"))

# Apply the thin-layer limit at 1 mPa s.
g = f*1e-8/6.95e-10
print("Corrected zeta (mV)", format(g, ".7g"))
