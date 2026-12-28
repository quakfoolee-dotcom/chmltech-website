from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5000.0  # Source density (W/m³)
B2 = 20.0  # Half thickness (mm)
B3 = 0.4  # Conductivity (W/m K)
B4 = 200.0  # Film coefficient (W/m² K)
B5 = 5.0  # Scale (K)
B6 = B2 / 1000  # Length (m)
B7 = B4 * B6 / B3  # Bi (1)
B8 = B1 * B6 ** 2 / (B3 * B5)  # Slab δ (1)
B9 = B8 / B7  # Uniform parameter (1)
B10 = exp(-1)  # Uniform maximum (1)
B11 = B9 / B10  # Relative load (1)

print('Length (m) = ', format(B6, ".8g"), sep="")
print('Bi (1) = ', format(B7, ".8g"), sep="")
print('Slab δ (1) = ', format(B8, ".8g"), sep="")
print('Uniform parameter (1) = ', format(B9, ".8g"), sep="")
print('Uniform maximum (1) = ', format(B10, ".8g"), sep="")
print('Relative load (1) = ', format(B11, ".8g"), sep="")
