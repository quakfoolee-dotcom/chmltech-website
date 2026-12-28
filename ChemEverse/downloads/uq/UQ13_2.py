from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.8  # Within variance
B2 = 0.12  # Variance of means
B3 = 100  # Retained count
B4 = 1.05  # Review threshold
B5 = B2 * B3  # Between term
B6 = ((B3 - 1) * B1 + B5) / B3  # Pooled variance estimate
B7 = sqrt(B6 / B1)  # Classical R
B8 = B4 - B7  # R margin
B9 = B1 * (B4 ** 2 - (B3 - 1) / B3)  # Maximum mean variance
B10 = B2 - B9  # Excess mean variance

print('Between term = ', format(B5, ".8g"), sep="")
print('Pooled variance estimate = ', format(B6, ".8g"), sep="")
print('Classical R = ', format(B7, ".8g"), sep="")
print('R margin = ', format(B8, ".8g"), sep="")
print('Maximum mean variance = ', format(B9, ".8g"), sep="")
print('Excess mean variance = ', format(B10, ".8g"), sep="")
