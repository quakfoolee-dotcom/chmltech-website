from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 240  # Elapsed time (s)
B2 = 0.15  # Volume fraction
B3 = 4  # Free speed (mm/s)
B4 = 4.65  # Exponent
B5 = 1 - B2  # Void fraction
B6 = B3 * B5 ** B4  # Speed (mm/s)
B7 = B2 * B6  # Flux (mm/s)
B8 = B1 * B6 / 1000  # Clear depth (m)
B9 = B1 * B7 / (1000 * (0.6 - B2))  # Bed rise (m)
B10 = 2 - B8 - B9  # Uniform zone (m)

print('Void fraction = ', format(B5, ".8g"), sep="")
print('Speed (mm/s) = ', format(B6, ".8g"), sep="")
print('Flux (mm/s) = ', format(B7, ".8g"), sep="")
print('Clear depth (m) = ', format(B8, ".8g"), sep="")
print('Bed rise (m) = ', format(B9, ".8g"), sep="")
print('Uniform zone (m) = ', format(B10, ".8g"), sep="")
