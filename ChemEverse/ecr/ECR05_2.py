from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 50  # Upper density (A/m²)
B2 = 300  # Limit (A/m²)
B3 = 100  # Measured rise (mV)
B4 = 0.25  # Series resistance (mΩ m²)
B5 = B4 * (B1 - 10)  # Extra solution loss (mV)
B6 = B3 - B5  # Corrected rise (mV)
B7 = 10 / (1 - 10 / B2)  # Lower kinetic density (A/m²)
B8 = B1 / (1 - B1 / B2)  # Upper kinetic density (A/m²)
B9 = log10(B8 / B7)  # Log interval (decades)
B10 = B6 / B9  # Anodic slope (mV/decade)
B11 = 1000 * 8.314 * 300 * log(10) / (96485 * B10)  # Apparent coefficient

print('Extra solution loss (mV) = ', format(B5, '.8g'), sep='')
print('Corrected rise (mV) = ', format(B6, '.8g'), sep='')
print('Lower kinetic density (A/m²) = ', format(B7, '.8g'), sep='')
print('Upper kinetic density (A/m²) = ', format(B8, '.8g'), sep='')
print('Log interval (decades) = ', format(B9, '.8g'), sep='')
print('Anodic slope (mV/decade) = ', format(B10, '.8g'), sep='')
print('Apparent coefficient = ', format(B11, '.8g'), sep='')
