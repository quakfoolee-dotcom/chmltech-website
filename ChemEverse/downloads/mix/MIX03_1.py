from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.25  # Impeller diameter (m)
B2 = 0.6  # Pumping number (–)
B3 = 4.0  # Speed (1/s)
B4 = 0.9  # Working volume (m³)
B5 = pi * B1 ** 2 / 4  # Disc area (m²)
B6 = B2 * B3 * B1 ** 3  # Discharge (m³/s)
B7 = B6 / B5  # Disc velocity (m/s)
B8 = pi * B1 * B3  # Tip speed (m/s)
B9 = B6 / B4  # Turnover rate (1/s)
B10 = 1 / B9  # Turnover time (s)

print('Disc area (m²) = ', format(B5, ".8g"), sep="")
print('Discharge (m³/s) = ', format(B6, ".8g"), sep="")
print('Disc velocity (m/s) = ', format(B7, ".8g"), sep="")
print('Tip speed (m/s) = ', format(B8, ".8g"), sep="")
print('Turnover rate (1/s) = ', format(B9, ".8g"), sep="")
print('Turnover time (s) = ', format(B10, ".8g"), sep="")
