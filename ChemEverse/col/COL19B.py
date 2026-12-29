from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 2  # First residual (% points)
b = -3  # Second residual (% points)
c = 16  # Proposed mean growth (%)
d = 2.5  # Prediction SD (% points)

# Residuals are observed minus predicted.
e = (a+b)/2
print("Mean error (% points)", format(e, ".7g"))

# Square before averaging.
f = sqrt((a**2+b**2)/2)
print("RMSE (% points)", format(f, ".7g"))

# Use a one-sided normal bound for a new observation.
g = c+1.645*d
print("Upper 95% bound (%)", format(g, ".7g"))

# Check the upper bound against specification.
h = 20-g
print("Remaining allowance (% points)", format(h, ".7g"))
