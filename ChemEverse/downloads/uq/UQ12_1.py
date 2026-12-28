from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.2  # Prior mean (K)
B2 = 0.8  # Observed mean (K)
B3 = 0.3  # Prior SD (K)
B4 = 0.6  # Check SD (K)
B5 = 4  # Checks
B6 = 0.9  # Bias threshold (K)
B7 = B5 * B3 ** 2 / (B4 ** 2 + B5 * B3 ** 2)  # Data share
B8 = B1 + (B2 - B1) * B7  # Updated bias (K)
B9 = 1 / sqrt(1 / B3 ** 2 + B5 / B4 ** 2)  # Posterior SD (K)
B10 = B8 - 1.96 * B9  # Lower credible endpoint (K)
B11 = B8 + 1.96 * B9  # Upper credible endpoint (K)
B12 = B6 - B11  # Bias margin (K)

print('Data share = ', format(B7, ".8g"), sep="")
print('Updated bias (K) = ', format(B8, ".8g"), sep="")
print('Posterior SD (K) = ', format(B9, ".8g"), sep="")
print('Lower credible endpoint (K) = ', format(B10, ".8g"), sep="")
print('Upper credible endpoint (K) = ', format(B11, ".8g"), sep="")
print('Bias margin (K) = ', format(B12, ".8g"), sep="")
