from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 2  # Salt molality (mol/kg)
B2 = 0.08  # β₀ (kg/mol)
B3 = 0.26  # β₁ (kg/mol)
B4 = 0.002  # Cφ (kg²/mol²)
B5 = sqrt(B1)  # Root strength
B6 = exp(-2 * B5)  # Decay factor
B7 = -0.392 * B5 / (1 + 1.2 * B5)  # Screening term
B8 = B2 + B3 * B6  # Binary interaction (kg/mol)
B9 = 1 + B7 + B1 * B8 + B4 * B1 ** 2  # Osmotic coefficient
B10 = -2 * 0.392 / 1.2 * log(1 + 1.2 * B5)  # Screening integral
B11 = B2 * B1 + B3 / 2 * (1 - (1 + 2 * B5) * B6) + B4 * B1 ** 2 / 2  # Interaction integral
B12 = B9 - 1 + B10 + B11  # Log mean coefficient
B13 = exp(B12)  # Mean coefficient
B14 = exp(-2 * 0.018015 * B1 * B9)  # Water activity

print('Root strength = ', format(B5, '.8g'), sep='')
print('Decay factor = ', format(B6, '.8g'), sep='')
print('Screening term = ', format(B7, '.8g'), sep='')
print('Binary interaction (kg/mol) = ', format(B8, '.8g'), sep='')
print('Osmotic coefficient = ', format(B9, '.8g'), sep='')
print('Screening integral = ', format(B10, '.8g'), sep='')
print('Interaction integral = ', format(B11, '.8g'), sep='')
print('Log mean coefficient = ', format(B12, '.8g'), sep='')
print('Mean coefficient = ', format(B13, '.8g'), sep='')
print('Water activity = ', format(B14, '.8g'), sep='')
