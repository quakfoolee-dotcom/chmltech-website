from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.5  # Distance (m)
B2 = 20  # Time (s)
B3 = 200  # Diameter (µm)
B4 = 1650  # Contrast (kg/m³)
B5 = B1 / B2  # Speed (m/s)
B6 = B3 / 1000000  # Diameter (m)
B7 = 1000 * B5 * B6 / 0.001  # Reynolds number
B8 = 4 * B4 * 9.81 * B6 / (3 * 1000 * B5 ** 2)  # Observed coefficient
B9 = 24 / B7 * (1 + 0.15 * B7 ** 0.687)  # Expected coefficient
B10 = 100 * (B8 / B9 - 1)  # Signed difference (%)

print('Speed (m/s) = ', format(B5, ".8g"), sep="")
print('Diameter (m) = ', format(B6, ".8g"), sep="")
print('Reynolds number = ', format(B7, ".8g"), sep="")
print('Observed coefficient = ', format(B8, ".8g"), sep="")
print('Expected coefficient = ', format(B9, ".8g"), sep="")
print('Signed difference (%) = ', format(B10, ".8g"), sep="")
