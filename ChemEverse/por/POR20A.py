from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 4  # Wash dose (pore volumes)
b = 0.35  # Drain saturation (1)
c = 80  # Drop (kPa)
d = 2  # Permeability (10⁻¹⁴ m²)
e = 0.6  # Thermal efficiency (1)

# One millimetre across one square metre is one litre.
f = 1*20*0.4
print("Pore volume (L)", format(f, ".7g"))

# Multiply the dose by the saturated inventory.
g = a*f
print("Wash water (L)", format(g, ".7g"))

# Apply Darcy flow through 20 mm and convert cubic metres per second into litres per minute.
h = 0.03*c*d
print("Delivery (L/min)", format(h, ".7g"))

# Divide clean water demand by the flow rate.
i = g/h
print("Wash time (min)", format(i, ".7g"))

# Integrate the mixed wash balance without short circuits.
j = 10*exp(-a)
print("Liquid concentration (g/L)", format(j, ".7g"))

# Use one kilogram of solvent per litre of dilute liquid.
k = b*f
print("Retained water (kg)", format(k, ".7g"))

# Multiply by retained litres before solvent evaporates.
l = j*k
print("Solute in product (g)", format(l, ".7g"))

# Subtract the specified final 0.3 kg of water.
m = k-0.3
print("Evaporated water (kg)", format(m, ".7g"))

# Use 2.4 MJ per kilogram evaporated and divide by overall efficiency.
n = 2.4*m/e
print("Supplied heat (MJ)", format(n, ".7g"))
