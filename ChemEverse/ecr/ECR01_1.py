from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = -40  # Right minus left (mV)
B2 = 10  # Activity ratio R/L
B3 = 300  # Temperature (K)
B4 = B1 / 1000  # Potential difference (V)
B5 = 8.314 * B3 * log(B2)  # Chemical work (J/mol)
B6 = 96485 * B4  # Electrical work (J/mol)
B7 = -1000 * B5 / 96485  # Reversal potential (mV)
B8 = B5 + B6  # Transfer energy (J/mol)

print('Potential difference (V) = ', format(B4, '.8g'), sep='')
print('Chemical work (J/mol) = ', format(B5, '.8g'), sep='')
print('Electrical work (J/mol) = ', format(B6, '.8g'), sep='')
print('Reversal potential (mV) = ', format(B7, '.8g'), sep='')
print('Transfer energy (J/mol) = ', format(B8, '.8g'), sep='')
