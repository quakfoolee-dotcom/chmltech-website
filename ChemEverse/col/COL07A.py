from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = -18  # Drift (µm/s)
b = 20  # Field (V/cm)
c = 1  # Viscosity (mPa s)
d = 1.45  # Henry factor (-)

# Convert centimetres to metres.
e = 100*b
print("Field (V/m)", format(e, ".7g"))

# Convert micrometres per second and rescale the mobility.
f = 100*a/e
print("Mobility (10⁻⁸ m²/V s)", format(f, ".7g"))

# Invert Henry’s equation. The viscosity and voltage conversions cancel.
g = 3*c*f*1e-8/(2*6.95e-10*d)
print("Zeta potential (mV)", format(g, ".7g"))

# Set the Henry factor to 1.5 for the thin-layer limit.
h = c*f*1e-8/6.95e-10
print("Thin-layer estimate (mV)", format(h, ".7g"))
