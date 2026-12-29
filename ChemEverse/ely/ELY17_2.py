from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 5.0  # Wash volume (diavolumes)
B2 = 0.5  # Salt B passage (1)
B3 = 0.9  # Salt A passage (1)
B4 = 2.0  # Initial B (mmol/L)
B5 = 100 * B1  # Make-up water (L)
B6 = 12 * exp(-B3 * B1)  # Salt A remaining (mmol/L)
B7 = B4 * exp(-B2 * B1)  # Salt B remaining (mmol/L)
B8 = 100 * B6  # Contribution of A (µS/cm)
B9 = 50 * B7  # Contribution of B (µS/cm)
B10 = B8 + B9  # Net conductivity (µS/cm)
B11 = (B3 * B8 + B2 * B9) / B10  # Apparent passage

print('Make-up water (L) = ', format(B5, '.8g'), sep='')
print('Salt A remaining (mmol/L) = ', format(B6, '.8g'), sep='')
print('Salt B remaining (mmol/L) = ', format(B7, '.8g'), sep='')
print('Contribution of A (µS/cm) = ', format(B8, '.8g'), sep='')
print('Contribution of B (µS/cm) = ', format(B9, '.8g'), sep='')
print('Net conductivity (µS/cm) = ', format(B10, '.8g'), sep='')
print('Apparent passage = ', format(B11, '.8g'), sep='')
