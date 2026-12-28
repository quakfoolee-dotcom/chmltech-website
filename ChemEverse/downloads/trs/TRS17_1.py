from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 30  # Half-width (mm)
B2 = 50  # Peak (kW/m³)
B3 = 1.5  # Conductivity (W/m K)
B4 = B1 / 1000  # Half-width (m)
B5 = 1000 * B2  # Peak (W/m³)
B6 = pi / (2 * B4)  # Wave number (1/m)
B7 = B5 / (B3 * B6 ** 2)  # Rise (K)
B8 = B6 * B7  # Gradient (K/m)
B9 = B3 * B8  # Flux (W/m²)

print('Half-width (m) = ', format(B4, ".8g"), sep="")
print('Peak (W/m³) = ', format(B5, ".8g"), sep="")
print('Wave number (1/m) = ', format(B6, ".8g"), sep="")
print('Rise (K) = ', format(B7, ".8g"), sep="")
print('Gradient (K/m) = ', format(B8, ".8g"), sep="")
print('Flux (W/m²) = ', format(B9, ".8g"), sep="")
