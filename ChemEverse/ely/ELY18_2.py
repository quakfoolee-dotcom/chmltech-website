from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 20.0  # Elapsed time (min)
B2 = 10.0  # Distribution coefficient (L/kg)
B3 = 2.0  # Flow (L/min)
B4 = 2.0  # Feed tracer (mmol/L)
B5 = 10 + 2 * B2  # Storage volume per cell (L)
B6 = B5 / B3  # Cell time (min)
B7 = B1 / B6  # Scaled time
B8 = B4 * (1 - exp(-B7))  # First cell (mmol/L)
B9 = B4 * (1 - (1 + B7) * exp(-B7))  # Second cell (mmol/L)
B10 = B5 * (B8 + B9)  # Inventory in both cells (mmol)
B11 = B1 * B3 * B4 - B10  # Cumulative discharge (mmol)

print('Storage volume per cell (L) = ', format(B5, '.8g'), sep='')
print('Cell time (min) = ', format(B6, '.8g'), sep='')
print('Scaled time = ', format(B7, '.8g'), sep='')
print('First cell (mmol/L) = ', format(B8, '.8g'), sep='')
print('Second cell (mmol/L) = ', format(B9, '.8g'), sep='')
print('Inventory in both cells (mmol) = ', format(B10, '.8g'), sep='')
print('Cumulative discharge (mmol) = ', format(B11, '.8g'), sep='')
