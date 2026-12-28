from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.4  # Prior SD (K)
B2 = 0.8  # Single SD (K)
B3 = 8  # Checks
B4 = 4  # Future count
B5 = 1  # Target half-width (K)
B6 = 1 / (1 / B1 ** 2 + B3 / B2 ** 2)  # Posterior variance (K²)
B7 = sqrt(B6 + B2 ** 2)  # Predictive SD (K)
B8 = 1.96 * B7  # Single half-width (K)
B9 = sqrt(B6 + B2 ** 2 / B4)  # Future mean SD (K)
B10 = 1.96 * B9  # Mean half-width (K)
B11 = B5 - B10  # Mean margin (K)

print('Posterior variance (K²) = ', format(B6, ".8g"), sep="")
print('Predictive SD (K) = ', format(B7, ".8g"), sep="")
print('Single half-width (K) = ', format(B8, ".8g"), sep="")
print('Future mean SD (K) = ', format(B9, ".8g"), sep="")
print('Mean half-width (K) = ', format(B10, ".8g"), sep="")
print('Mean margin (K) = ', format(B11, ".8g"), sep="")
