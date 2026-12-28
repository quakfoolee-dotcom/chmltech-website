from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2  # Pressure coefficient
B2 = 9  # Interaction coefficient
B3 = 1  # Tolerance (flux units)
B4 = B1 - B2  # Low slope
B5 = B1 + B2  # High slope
B6 = (abs(B4) + abs(B1) + abs(B5)) / 3  # Grid mean magnitude
B7 = (B1 ** 2 + B2 ** 2) / (2 * B2)  # Continuous mean magnitude
B8 = abs(B6 - B7)  # Grid error
B9 = B8 - B3  # Excess over tolerance

print('Low slope = ', format(B4, ".8g"), sep="")
print('High slope = ', format(B5, ".8g"), sep="")
print('Grid mean magnitude = ', format(B6, ".8g"), sep="")
print('Continuous mean magnitude = ', format(B7, ".8g"), sep="")
print('Grid error = ', format(B8, ".8g"), sep="")
print('Excess over tolerance = ', format(B9, ".8g"), sep="")
