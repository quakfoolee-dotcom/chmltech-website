from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 2  # Total flux (mm/min)
b = 4  # Oil to water viscosity (1)
c = 0.35  # Porosity (1)

# Solve the tangent equation for the nonzero root.
d = 1/sqrt(1+b)
print("Shock saturation (1)", format(d, ".7g"))

# Evaluate fractional flow just behind the front.
e = b*d**2/(b*d**2+(1-d)**2)
print("Fraction at shock (1)", format(e, ".7g"))

# Connect this state to the oil-saturated initial state in the fractional-flow plane.
f = e/d
print("Secant slope (1)", format(f, ".7g"))

# Multiply the secant slope by pore velocity.
g = a*f/c
print("Shock speed (mm/min)", format(g, ".7g"))

# Divide column length by conservative shock speed.
h = 1000/g
print("Breakthrough (min)", format(h, ".7g"))
