from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 80.0  # Target (%)
B2 = 0.05  # Rate (1/s)
B3 = 100.0  # Outer radius (mm)
B4 = 40.0  # Inner radius (mm)
B5 = 0.5  # Length (m)
B6 = pi * (B3 ** 2 - B4 ** 2) / 1000000  # Area (m²)
B7 = B5 * B6  # Volume (m³)
B8 = sqrt(B3 ** 2 - B1 * (B3 ** 2 - B4 ** 2) / 100)  # Entry radius (mm)
B9 = log(B3 / B8)  # Drift number
B10 = B9 / B2  # Residence (s)
B11 = 3600 * B7 / B10  # Feed (m³/h)

print('Area (m²) = ', format(B6, ".8g"), sep="")
print('Volume (m³) = ', format(B7, ".8g"), sep="")
print('Entry radius (mm) = ', format(B8, ".8g"), sep="")
print('Drift number = ', format(B9, ".8g"), sep="")
print('Residence (s) = ', format(B10, ".8g"), sep="")
print('Feed (m³/h) = ', format(B11, ".8g"), sep="")
