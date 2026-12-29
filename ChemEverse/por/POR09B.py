from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.58  # Water saturation (1)
b = 0.18  # Residual water (1)
c = 0.16  # Residual oil (1)
d = 0.24  # Measured krw (1)
e = 0.8  # Endpoint krw (1)

# Remove both residual populations.
f = 1-b-c
print("Mobile interval (1)", format(f, ".7g"))

# Shift and rescale the measured water fraction.
g = (a-b)/f
print("Effective saturation (1)", format(g, ".7g"))

# Divide by the endpoint value.
h = d/e
print("Normalized mobility curve (1)", format(h, ".7g"))

# Solve the power law with natural logarithms.
i = log(h)/log(g)
print("Corey exponent (1)", format(i, ".7g"))
