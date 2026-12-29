from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 0.6  # First gap (nm)
b = 1.2  # Second gap (nm)
c = 90  # First residual (pN)
d = 18  # Second residual (pN)
e = 1.5  # Test gap (nm)

# Cancel the unknown force amplitude.
f = log(c/d)
print("Log force ratio (-)", format(f, ".7g"))

# Divide the gap increment by the log ratio.
g = (b-a)/f
print("Decay length (nm)", format(g, ".7g"))

# Extrapolate the residual to the chosen origin.
h = c*exp(a/g)
print("Amplitude (pN)", format(h, ".7g"))

# Evaluate at a third gap without refitting.
i = h*exp(-e/g)
print("Predicted residual (pN)", format(i, ".7g"))
