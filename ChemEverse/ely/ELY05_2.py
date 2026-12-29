from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 0.04  # Final molality (mol/kg)
B2 = 0.6  # Linear coefficient B (1)
B3 = 0.02  # Reference salt (mol)
B4 = 0.96  # Reference coefficient (1)
B5 = sqrt(B1 / 1)  # Root of normalized molality
B6 = -1.17 * B5 + B2 * B1  # Log mean coefficient
B7 = exp(B6)  # Mean coefficient
B8 = 1 - 0.39 * B5 + B2 * B1 / 2  # Osmotic coefficient
B9 = exp(-2 * 0.01801528 * B1 * B8)  # Water activity
B10 = B1 * B8 / B4  # Reference molality (mol/kg)
B11 = B3 / B10  # Reference water mass (kg)

print('Root of normalized molality = ', format(B5, '.8g'), sep='')
print('Log mean coefficient = ', format(B6, '.8g'), sep='')
print('Mean coefficient = ', format(B7, '.8g'), sep='')
print('Osmotic coefficient = ', format(B8, '.8g'), sep='')
print('Water activity = ', format(B9, '.8g'), sep='')
print('Reference molality (mol/kg) = ', format(B10, '.8g'), sep='')
print('Reference water mass (kg) = ', format(B11, '.8g'), sep='')
