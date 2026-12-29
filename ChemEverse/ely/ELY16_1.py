from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 20.0  # Bath salt (mmol/L)
B2 = 30.0  # Fixed sites (mmol)
B3 = 1.0  # Pore water (L)
B4 = 298.0  # Temperature (K)
B5 = B2 / B3  # Fixed charge density (mmol/L)
B6 = sqrt(B5 ** 2 + 4 * B1 ** 2)  # Total mobile ions (mmol/L)
B7 = (B6 + B5) / 2  # Counterion (mmol/L)
B8 = B1 ** 2 / B7  # Co-ion (mmol/L)
B9 = 100 * B8 / B1  # Co-ion partition (%)
B10 = -1000 * 8.314462618 * B4 / 96485.33212 * log(B7 / B1)  # Donnan potential (mV)
B11 = 8.314462618 * B4 * (B6 - 2 * B1) / 1000  # Ionic pressure term (kPa)

print('Fixed charge density (mmol/L) = ', format(B5, '.8g'), sep='')
print('Total mobile ions (mmol/L) = ', format(B6, '.8g'), sep='')
print('Counterion (mmol/L) = ', format(B7, '.8g'), sep='')
print('Co-ion (mmol/L) = ', format(B8, '.8g'), sep='')
print('Co-ion partition (%) = ', format(B9, '.8g'), sep='')
print('Donnan potential (mV) = ', format(B10, '.8g'), sep='')
print('Ionic pressure term (kPa) = ', format(B11, '.8g'), sep='')
