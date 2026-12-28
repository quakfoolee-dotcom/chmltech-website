from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2  # Fast SD (K)
B2 = 1  # Slow SD (K)
B3 = -0.8  # Correlation
B4 = 1.5  # SD budget (K)
B5 = B3 * B1 * B2  # Covariance (K²)
B6 = sqrt(B1 ** 2 + B2 ** 2)  # Independent SD (K)
B7 = B2 ** 2 + B1 ** 2 + 2 * B5  # Sum variance (K²)
B8 = sqrt(B7)  # Sum SD (K)
B9 = B6 - B8  # Independence excess (K)
B10 = B4 - B8  # Margin (K)

print('Covariance (K²) = ', format(B5, ".8g"), sep="")
print('Independent SD (K) = ', format(B6, ".8g"), sep="")
print('Sum variance (K²) = ', format(B7, ".8g"), sep="")
print('Sum SD (K) = ', format(B8, ".8g"), sep="")
print('Independence excess (K) = ', format(B9, ".8g"), sep="")
print('Margin (K) = ', format(B10, ".8g"), sep="")
