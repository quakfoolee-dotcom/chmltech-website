from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 20  # Gas void (%)
B2 = 30  # Blocked area (%)
B3 = 1000  # Current density (A/m²)
B4 = 2  # Gap (mm)
B5 = 20  # Conductivity (S/m)
B6 = 120  # Tafel slope (mV/decade)
B7 = B3 / (1 - B2 / 100)  # Wetted density (A/m²)
B8 = B5 * (1 - B1 / 100) ** 1.5  # Effective conductivity (S/m)
B9 = B3 * B4 / B5  # Clear gap drop (mV)
B10 = B3 * B4 / B8  # Bubbly gap drop (mV)
B11 = B10 - B9  # Extra gap drop (mV)
B12 = B6 * log10(B7 / B3)  # Extra activation (mV)
B13 = B11 + B12  # Combined penalty (mV)

print('Wetted density (A/m²) = ', format(B7, '.8g'), sep='')
print('Effective conductivity (S/m) = ', format(B8, '.8g'), sep='')
print('Clear gap drop (mV) = ', format(B9, '.8g'), sep='')
print('Bubbly gap drop (mV) = ', format(B10, '.8g'), sep='')
print('Extra gap drop (mV) = ', format(B11, '.8g'), sep='')
print('Extra activation (mV) = ', format(B12, '.8g'), sep='')
print('Combined penalty (mV) = ', format(B13, '.8g'), sep='')
