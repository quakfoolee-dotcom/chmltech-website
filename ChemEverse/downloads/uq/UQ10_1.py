from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3  # Centre (mg/L)
B2 = 1.5  # Half-span (mg/L)
B3 = 0.02  # Noise SD (AU)
B4 = 8  # Total readings
B5 = B1 ** 2 + B2 ** 2  # Second moment (mg²/L²)
B6 = -B1 / sqrt(B5)  # Correlation
B7 = B3 ** 2 / (B4 * B2 ** 2)  # Gain variance (AU² L²/mg²)
B8 = B5 * B7  # Offset variance (AU²)
B9 = B8 - B1 ** 2 * B7  # Centre variance (AU²)
B10 = (B8 + B1 ** 2 * B7) / B9  # Variance inflation factor

print('Second moment (mg²/L²) = ', format(B5, ".8g"), sep="")
print('Correlation = ', format(B6, ".8g"), sep="")
print('Gain variance (AU² L²/mg²) = ', format(B7, ".8g"), sep="")
print('Offset variance (AU²) = ', format(B8, ".8g"), sep="")
print('Centre variance (AU²) = ', format(B9, ".8g"), sep="")
print('Variance inflation factor = ', format(B10, ".8g"), sep="")
