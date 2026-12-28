from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3  # Run SD (points)
B2 = 4  # Runs per corner
B3 = 4  # Target half-width (points)
B4 = B1 ** 2 / B2  # Cell variance (points²)
B5 = sqrt(2 * B4)  # Conditional speed SE (points)
B6 = sqrt(2) * B5  # Difference SE (points)
B7 = B6 / 2  # AB standard error (points)
B8 = 1.96 * B6  # 95% half-width (points)
B9 = B2 * (B8 / B3) ** 2  # Continuous repeats per corner

print('Cell variance (points²) = ', format(B4, ".8g"), sep="")
print('Conditional speed SE (points) = ', format(B5, ".8g"), sep="")
print('Difference SE (points) = ', format(B6, ".8g"), sep="")
print('AB standard error (points) = ', format(B7, ".8g"), sep="")
print('95% half-width (points) = ', format(B8, ".8g"), sep="")
print('Continuous repeats per corner = ', format(B9, ".8g"), sep="")
