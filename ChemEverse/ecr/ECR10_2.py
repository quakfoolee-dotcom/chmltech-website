from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 64  # Cells
B2 = 1  # Area (m²)
B3 = 20  # Film velocity (µm/s)
B4 = 20  # Surface velocity (µm/s)
B5 = 10  # Flow (mL/s)
B6 = 100  # Feed (mol/m³)
B7 = B3 * B4 / (B3 + B4)  # Overall velocity (µm/s)
B8 = B7 * B2 / B5  # Transfer number
B9 = B6 * exp(-B8)  # Exact outlet (mol/m³)
B10 = 1 / (1 + B8 / B1)  # Cell retention
B11 = B6 * B10 ** B1  # Numerical outlet (mol/m³)
B12 = 96485 * B5 * (B6 - B11) / 1000000  # Numerical current (A)
B13 = 100 * (B11 / B9 - 1)  # Relative outlet error (%)

print('Overall velocity (µm/s) = ', format(B7, '.8g'), sep='')
print('Transfer number = ', format(B8, '.8g'), sep='')
print('Exact outlet (mol/m³) = ', format(B9, '.8g'), sep='')
print('Cell retention = ', format(B10, '.8g'), sep='')
print('Numerical outlet (mol/m³) = ', format(B11, '.8g'), sep='')
print('Numerical current (A) = ', format(B12, '.8g'), sep='')
print('Relative outlet error (%) = ', format(B13, '.8g'), sep='')
