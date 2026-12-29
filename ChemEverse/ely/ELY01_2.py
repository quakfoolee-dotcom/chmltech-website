from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 10  # Analytical salt (mmol/L)
B2 = 50  # Paired fraction (%)
B3 = 300  # Temperature (K)
B4 = 1  # Solution volume (L)
B5 = B1 * B4  # Analytical amount (mmol)
B6 = B5 * B2 / 100  # Neutral pairs (mmol)
B7 = B5 - B6  # Each free ion (mmol)
B8 = 2 * B7 + B6  # Independent entities (mmol)
B9 = B8 / B4  # Entity concentration (mmol/L)
B10 = B8 / B5  # Apparent factor
B11 = 8.314462618 * B3 * B9 / 1000  # Osmotic pressure (kPa)

print('Analytical amount (mmol) = ', format(B5, '.8g'), sep='')
print('Neutral pairs (mmol) = ', format(B6, '.8g'), sep='')
print('Each free ion (mmol) = ', format(B7, '.8g'), sep='')
print('Independent entities (mmol) = ', format(B8, '.8g'), sep='')
print('Entity concentration (mmol/L) = ', format(B9, '.8g'), sep='')
print('Apparent factor = ', format(B10, '.8g'), sep='')
print('Osmotic pressure (kPa) = ', format(B11, '.8g'), sep='')
