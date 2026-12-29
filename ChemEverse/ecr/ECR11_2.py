from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 2  # Recycle ratio
B2 = 1  # Area (m²)
B3 = 20  # Transfer velocity (µm/s)
B4 = 10  # Fresh flow (mL/s)
B5 = 40  # Fresh feed (mol/m³)
B6 = (1 + B1) * B4  # Channel flow (mL/s)
B7 = exp(-B3 * B2 / B6)  # Pass retention
B8 = B5 / (1 + B1 * (1 - B7))  # Mixed inlet (mol/m³)
B9 = B7 * B8  # Product (mol/m³)
B10 = 100 * (1 - B9 / B5)  # Overall conversion (%)
B11 = 96485 * B3 * B8 / 1000000  # Inlet current density (A/m²)
B12 = 96485 * B4 * (B5 - B9) / 1000000  # Net target current (A)

print('Channel flow (mL/s) = ', format(B6, '.8g'), sep='')
print('Pass retention = ', format(B7, '.8g'), sep='')
print('Mixed inlet (mol/m³) = ', format(B8, '.8g'), sep='')
print('Product (mol/m³) = ', format(B9, '.8g'), sep='')
print('Overall conversion (%) = ', format(B10, '.8g'), sep='')
print('Inlet current density (A/m²) = ', format(B11, '.8g'), sep='')
print('Net target current (A) = ', format(B12, '.8g'), sep='')
