from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 12  # Reference (K)
B2 = 3.2  # Coarse excess (%)
B3 = 0.8  # Fine excess (%)
B4 = B1 * B2 / 100  # Coarse error (K)
B5 = B1 * B3 / 100  # Fine error (K)
B6 = B1 + B4  # Coarse rise (K)
B7 = B1 + B5  # Fine rise (K)
B8 = (B6 - B7) / 3  # Correction (K)
B9 = B7 - B8  # Extrapolation (K)

print('Coarse error (K) = ', format(B4, ".8g"), sep="")
print('Fine error (K) = ', format(B5, ".8g"), sep="")
print('Coarse rise (K) = ', format(B6, ".8g"), sep="")
print('Fine rise (K) = ', format(B7, ".8g"), sep="")
print('Correction (K) = ', format(B8, ".8g"), sep="")
print('Extrapolation (K) = ', format(B9, ".8g"), sep="")
