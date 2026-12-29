from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 0.75  # AX fraction (1)
B2 = 0.5  # Salt molality (mol/kg)
B3 = 0.2  # M–X coefficient (kg/mol)
B4 = -0.04  # M–Y coefficient (kg/mol)
B5 = B1 * B2  # X molality (mol/kg)
B6 = B2 - B5  # Y molality (mol/kg)
B7 = sqrt(B2)  # Root strength
B8 = -4 * 0.509 * B7 / (1 + 1.5 * B7)  # Screening term
B9 = B3 * B5 + B4 * B6  # Specific correction
B10 = B8 + B9  # Log coefficient
B11 = 10 ** B10  # Tracer coefficient
B12 = B11 / 10 ** (B8 + B4 * B2)  # Ratio to AY bath

print('X molality (mol/kg) = ', format(B5, '.8g'), sep='')
print('Y molality (mol/kg) = ', format(B6, '.8g'), sep='')
print('Root strength = ', format(B7, '.8g'), sep='')
print('Screening term = ', format(B8, '.8g'), sep='')
print('Specific correction = ', format(B9, '.8g'), sep='')
print('Log coefficient = ', format(B10, '.8g'), sep='')
print('Tracer coefficient = ', format(B11, '.8g'), sep='')
print('Ratio to AY bath = ', format(B12, '.8g'), sep='')
