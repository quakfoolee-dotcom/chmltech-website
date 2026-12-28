from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2  # Intercept SD (kg/h)
B2 = 1.5  # Slope SD (kg/h)
B3 = 0.5  # Correlation
B4 = 2  # Run SD (kg/h)
B5 = 0.3  # Minimum additional gain (nat)
B6 = B1 * B2 * B3  # Covariance ((kg/h)²)
B7 = B1 ** 2 + B2 ** 2 + 2 * B6  # Latent variance ((kg/h)²)
B8 = log(1 + B7 / B4 ** 2) / 2  # Information (nat)
B9 = log(1 + 2 * B7 / B4 ** 2) / 2  # Two-run information (nat)
B10 = B9 - B8  # Repeat gain (nat)
B11 = B10 - B5  # Repeat margin (nat)

print('Covariance ((kg/h)²) = ', format(B6, ".8g"), sep="")
print('Latent variance ((kg/h)²) = ', format(B7, ".8g"), sep="")
print('Information (nat) = ', format(B8, ".8g"), sep="")
print('Two-run information (nat) = ', format(B9, ".8g"), sep="")
print('Repeat gain (nat) = ', format(B10, ".8g"), sep="")
print('Repeat margin (nat) = ', format(B11, ".8g"), sep="")
