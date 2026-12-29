from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 10  # Dryer feed solids (wt%)
b = 100  # Dry solids (kg/h)
c = 2  # Product water (wt%)
d = 2300  # Latent heat (kJ/kg)

# Divide dry throughput by the dry fraction.
e = 100*b/a
print("Feed rate (kg/h)", format(e, ".7g"))

# Retain the specified water in the powder.
f = b/(1-c/100)
print("Powder rate (kg/h)", format(f, ".7g"))

# Subtract the total powder stream, including its water.
g = e-f
print("Evaporation (kg/h)", format(g, ".7g"))

# Convert kilojoules per hour to kilowatts.
h = g*d/3600
print("Latent duty (kW)", format(h, ".7g"))

# Product mass cancels when comparing equal throughput.
i = 50*b-e
print("Avoided evaporation vs 2 wt% (kg/h)", format(i, ".7g"))
