from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 10  # Time (thousand h)
B2 = 200  # Cell count
B3 = 3  # Mean slope (µV/h)
B4 = 2  # Individual spread (µV/h)
B5 = 1.5  # Shared spread (µV/h)
B6 = 1800  # Initial voltage (mV)
B7 = B6 + B1 * B3  # Expected cell voltage (mV)
B8 = B4 / sqrt(B2)  # Independent mean spread (µV/h)
B9 = sqrt(B5 ** 2 + B8 ** 2)  # Combined slope spread (µV/h)
B10 = B1 * B9  # Voltage spread (mV)
B11 = B7 + 1.645 * B10  # Upper mean voltage (mV)
B12 = B2 * B11 / 1000  # Upper stack voltage (V)

print('Expected cell voltage (mV) = ', format(B7, '.8g'), sep='')
print('Independent mean spread (µV/h) = ', format(B8, '.8g'), sep='')
print('Combined slope spread (µV/h) = ', format(B9, '.8g'), sep='')
print('Voltage spread (mV) = ', format(B10, '.8g'), sep='')
print('Upper mean voltage (mV) = ', format(B11, '.8g'), sep='')
print('Upper stack voltage (V) = ', format(B12, '.8g'), sep='')
