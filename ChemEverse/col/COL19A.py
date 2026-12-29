from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 1.1  # Dose (% of dry mass)
b = 10  # Solids (wt%)
c = 5  # Ionic strength (mM)
d = 8  # pH (-)
e = 25  # Temperature (°C)

# Use the fitted shift with crowding and salt on a natural log scale.
f = 0.8+0.035*(b-5)+0.08*log(c)
print("Preferred dose (%)", format(f, ".7g"))

# Evaluate the synthetic quadratic response at this setting.
g = 4+0.45*(b-5)+2*log(1+c)+1.4*(d-8)**2+16*(a-f)**2
print("Growth (%)", format(g, ".7g"))

# Exponentiate the fitted log-viscosity trend.
h = 0.055*exp(0.21*(b-5)+0.16*(a-1)**2-0.02*(e-25))
print("Viscosity (Pa s)", format(h, ".7g"))

# Normalize each remaining allowance and take the smaller one.
i = 100*min(1-g/20,1-h/0.5)
print("Limiting margin (%)", format(i, ".7g"))
