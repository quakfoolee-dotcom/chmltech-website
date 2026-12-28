from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.02  # Initial coefficient (1/min)
B2 = 2.0  # Feedback number (1)
B3 = max(0, 1 - 1 / B2)  # Peak conversion (1)
B4 = B3 / 2  # Midpoint (1)
B5 = exp(-B2 * 0)  # Initial integrand (1)
B6 = exp(-B2 * B4) / (1 - B4)  # Middle integrand (1)
B7 = exp(-B2 * B3) / (1 - B3)  # Final integrand (1)
B8 = B3 * (B5 + 4 * B6 + B7) / (6 * B1)  # Time to peak (min)

print('Peak conversion (1) = ', format(B3, ".8g"), sep="")
print('Midpoint (1) = ', format(B4, ".8g"), sep="")
print('Initial integrand (1) = ', format(B5, ".8g"), sep="")
print('Middle integrand (1) = ', format(B6, ".8g"), sep="")
print('Final integrand (1) = ', format(B7, ".8g"), sep="")
print('Time to peak (min) = ', format(B8, ".8g"), sep="")
