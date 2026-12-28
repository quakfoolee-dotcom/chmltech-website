from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 10.0  # Engulfment rate (1/s)
B2 = 130.0  # Contact time (ms)
B3 = 8.0  # Exchange rate (1/s)
B4 = 6.0  # Initial excess (g/L)
B5 = B1 * B2 / 1000  # Engulfment exposure (–)
B6 = exp(B5)  # Volume ratio (–)
B7 = B4 / B6  # Engulfed excess (g/L)
B8 = B3 * B2 / 1000  # Exchange exposure (–)
B9 = B4 * exp(-B8)  # Exchange excess (g/L)
B10 = B7 / B9  # Prediction ratio (–)

print('Engulfment exposure (–) = ', format(B5, ".8g"), sep="")
print('Volume ratio (–) = ', format(B6, ".8g"), sep="")
print('Engulfed excess (g/L) = ', format(B7, ".8g"), sep="")
print('Exchange exposure (–) = ', format(B8, ".8g"), sep="")
print('Exchange excess (g/L) = ', format(B9, ".8g"), sep="")
print('Prediction ratio (–) = ', format(B10, ".8g"), sep="")
