from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 1.1  # Acid total (µmol/L)
B2 = 1.0  # Base total (µmol/L)
B3 = 14.0  # Water pKw
B4 = 0.8  # Shared activity coefficient
B5 = B1 - B2  # Signed acid excess (µmol/L)
B6 = 10 ** (12 - B3) / B4 ** 2  # Water concentration product ((µmol/L)²)
B7 = sqrt(B5 ** 2 + 4 * B6)  # Root separation (µmol/L)
B8 = max(B5, 0) + 2 * B6 / (B7 + abs(B5))  # Hydrogen ion (µmol/L)
B9 = B6 / B8  # Hydroxide ion (µmol/L)
B10 = 6 - log10(B4 * B8)  # Activity pH

print('Signed acid excess (µmol/L) = ', format(B5, '.8g'), sep='')
print('Water concentration product ((µmol/L)²) = ', format(B6, '.8g'), sep='')
print('Root separation (µmol/L) = ', format(B7, '.8g'), sep='')
print('Hydrogen ion (µmol/L) = ', format(B8, '.8g'), sep='')
print('Hydroxide ion (µmol/L) = ', format(B9, '.8g'), sep='')
print('Activity pH = ', format(B10, '.8g'), sep='')
