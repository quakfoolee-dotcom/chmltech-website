from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 24.0  # Campaign duration (h)
B2 = 32.0  # Correlation time (min)
B3 = 2.3  # Start-up exclusion (h)
B4 = 1.35  # Reading deviation (g/L)
B5 = 60 * (B1 - B3)  # Stable window (min)
B6 = B5 / 2  # Nominal sample count (–)
B7 = exp(-2 / B2)  # Lag-one correlation (–)
B8 = (1 + B7) / (1 - B7)  # Inflation factor (–)
B9 = B6 / B8  # Effective sample count (–)
B10 = B4 / sqrt(B9)  # Mean standard error (g/L)

print('Stable window (min) = ', format(B5, ".8g"), sep="")
print('Nominal sample count (–) = ', format(B6, ".8g"), sep="")
print('Lag-one correlation (–) = ', format(B7, ".8g"), sep="")
print('Inflation factor (–) = ', format(B8, ".8g"), sep="")
print('Effective sample count (–) = ', format(B9, ".8g"), sep="")
print('Mean standard error (g/L) = ', format(B10, ".8g"), sep="")
