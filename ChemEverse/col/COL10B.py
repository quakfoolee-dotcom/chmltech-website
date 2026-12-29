from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 40  # Free concentration (mg/L)
b = 0.05  # Affinity (L/mg)
c = 120  # Accessible contacts (-)

# Estimate coverage from the measured free concentration.
d = a*b/(1+a*b)
print("Occupied fraction (-)", format(d, ".7g"))

# Count both orientations of one occupied and one free site.
e = 2*d*(1-d)
print("Unlike-site probability (-)", format(e, ".7g"))

# Multiply a probability by the number sampled.
f = c*e
print("Candidate contacts (-)", format(f, ".7g"))

# Half occupancy maximizes this proxy.
g = 1/b
print("Peak concentration (mg/L)", format(g, ".7g"))
