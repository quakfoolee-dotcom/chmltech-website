from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 10  # Stack current (A)
B2 = 10  # Water transfer (%)
B3 = 10  # Cell pairs
B4 = 90  # Net efficiency (%)
B5 = 50  # Each feed (mL/s)
B6 = 100  # Feed salt (mol/m³)
B7 = B5 * B6 / 1000  # Feed salt rate (mmol/s)
B8 = B1 * B3 * B4 * 10 / 96485  # Transferred salt (mmol/s)
B9 = B5 * (1 - B2 / 100)  # Diluate flow (mL/s)
B10 = B5 * (1 + B2 / 100)  # Concentrate flow (mL/s)
B11 = 100 * B8 / B7  # Salt removal (%)
B12 = 1000 * (B7 + B8) / B10  # Concentrate salt (mol/m³)
B13 = 1000 * (B7 - B8) / B9  # Diluate salt (mol/m³)

print('Feed salt rate (mmol/s) = ', format(B7, '.8g'), sep='')
print('Transferred salt (mmol/s) = ', format(B8, '.8g'), sep='')
print('Diluate flow (mL/s) = ', format(B9, '.8g'), sep='')
print('Concentrate flow (mL/s) = ', format(B10, '.8g'), sep='')
print('Salt removal (%) = ', format(B11, '.8g'), sep='')
print('Concentrate salt (mol/m³) = ', format(B12, '.8g'), sep='')
print('Diluate salt (mol/m³) = ', format(B13, '.8g'), sep='')
