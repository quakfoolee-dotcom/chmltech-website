from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.02  # Noise (AU)
B2 = 2  # Half-span (mg/L)
B3 = 4  # Centre (mg/L)
B4 = 8  # Count
B5 = 0.02  # Allowed half-width (AU)
B6 = B1 * sqrt((1 + (B3 / B2) ** 2) / B4)  # Reference SE (AU)
B7 = 1.96 * B6  # Current half-width (AU)
B8 = B1 / sqrt(B4)  # Centred SE (AU)
B9 = 1.96 * B8  # Centred half-width (AU)
B10 = B5 - B7  # Current margin (AU)
B11 = B5 - B9  # Centred margin (AU)

print('Reference SE (AU) = ', format(B6, ".8g"), sep="")
print('Current half-width (AU) = ', format(B7, ".8g"), sep="")
print('Centred SE (AU) = ', format(B8, ".8g"), sep="")
print('Centred half-width (AU) = ', format(B9, ".8g"), sep="")
print('Current margin (AU) = ', format(B10, ".8g"), sep="")
print('Centred margin (AU) = ', format(B11, ".8g"), sep="")
