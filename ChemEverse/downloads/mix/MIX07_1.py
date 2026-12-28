from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 10.0  # Exchange rate (L/s)
B2 = 600.0  # Vessel volume (L)
B3 = 0.3  # Zone fraction (–)
B4 = 5.0  # Residual contrast (%)
B5 = B2 * B3  # First zone (L)
B6 = B2 - B5  # Second zone (L)
B7 = B1 / B5  # First rate (1/s)
B8 = B1 / B6  # Second rate (1/s)
B9 = 1 / (B7 + B8)  # Contrast time (s)
B10 = -B9 * log(B4 / 100)  # Blend time (s)

print('First zone (L) = ', format(B5, ".8g"), sep="")
print('Second zone (L) = ', format(B6, ".8g"), sep="")
print('First rate (1/s) = ', format(B7, ".8g"), sep="")
print('Second rate (1/s) = ', format(B8, ".8g"), sep="")
print('Contrast time (s) = ', format(B9, ".8g"), sep="")
print('Blend time (s) = ', format(B10, ".8g"), sep="")
