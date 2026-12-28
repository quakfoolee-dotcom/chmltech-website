from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.01  # Shared probability
B2 = 0.05  # A conditional
B3 = 0.04  # B conditional
B4 = 0.5  # Demand rate (1/y)
B5 = 0.5  # Conditional effect
B6 = 1 - B1  # Support present
B7 = B2 * B3  # Conditional joint
B8 = B6 * B7  # Residual branch
B9 = B1 + B8  # Joint probability
B10 = 100 * B1 / B9  # Shared share (%)
B11 = B9 * B4 * B5  # Effect rate (1/y)

print('Support present = ', format(B6, ".8g"), sep="")
print('Conditional joint = ', format(B7, ".8g"), sep="")
print('Residual branch = ', format(B8, ".8g"), sep="")
print('Joint probability = ', format(B9, ".8g"), sep="")
print('Shared share (%) = ', format(B10, ".8g"), sep="")
print('Effect rate (1/y) = ', format(B11, ".8g"), sep="")
