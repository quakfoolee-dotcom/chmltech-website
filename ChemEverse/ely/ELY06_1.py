from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 0.01  # Total strength (mol/kg)
B2 = 4  # Closest approach (Å)
B3 = 1  # Charge magnitude (1)
B4 = 10  # Tracer per ion (µmol/kg)
B5 = sqrt(B1)  # Normalized root strength
B6 = 1 + 0.328 * B2 * B5  # Screening denominator
B7 = -0.509 * B3 ** 2 * B5 / B6  # Extended log coefficient
B8 = 10 ** B7  # Extended coefficient
B9 = -0.509 * B3 ** 2 * (B5 / (1 + B5) - 0.3 * B1)  # Davies log coefficient
B10 = 10 ** B9  # Davies coefficient
B11 = (B8 - B10) * B4  # Scaled activity gap

print('Normalized root strength = ', format(B5, '.8g'), sep='')
print('Screening denominator = ', format(B6, '.8g'), sep='')
print('Extended log coefficient = ', format(B7, '.8g'), sep='')
print('Extended coefficient = ', format(B8, '.8g'), sep='')
print('Davies log coefficient = ', format(B9, '.8g'), sep='')
print('Davies coefficient = ', format(B10, '.8g'), sep='')
print('Scaled activity gap = ', format(B11, '.8g'), sep='')
