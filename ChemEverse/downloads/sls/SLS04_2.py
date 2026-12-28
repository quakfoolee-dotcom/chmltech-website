from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 80  # Cluster diameter (µm)
B2 = 20  # Primary diameter (µm)
B3 = 2  # Dimension
B4 = 1650  # Contrast (kg/m³)
B5 = B1 / B2  # Size ratio
B6 = B5 ** B3  # Primary count
B7 = B6 / B5 ** 3  # Mineral fraction
B8 = B4 * B7  # Cluster contrast (kg/m³)
B9 = B1 / 1000000  # Diameter (m)
B10 = 1000 * 9.81 * B8 * B9 ** 2 / (18 * 0.002)  # Slip (mm/s)

print('Size ratio = ', format(B5, ".8g"), sep="")
print('Primary count = ', format(B6, ".8g"), sep="")
print('Mineral fraction = ', format(B7, ".8g"), sep="")
print('Cluster contrast (kg/m³) = ', format(B8, ".8g"), sep="")
print('Diameter (m) = ', format(B9, ".8g"), sep="")
print('Slip (mm/s) = ', format(B10, ".8g"), sep="")
