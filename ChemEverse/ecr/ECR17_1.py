from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 20  # Pulse duration (s)
B2 = 10  # Discharge current (A)
B3 = 70  # Initial charge (%)
B4 = 5  # Capacity (Ah)
B5 = 12  # Series resistance (mΩ)
B6 = 20  # Branch resistance (mΩ)
B7 = 1000  # Capacitance (F)
B8 = B2 * B1 / 3600  # Charge removed (Ah)
B9 = B3 / 100 - B8 / B4  # Remaining fraction
B10 = 3.2 + 0.8 * B9  # Relaxed voltage (V)
B11 = B5 * B2 / 1000  # Instantaneous loss (V)
B12 = B6 * B7 / 1000  # Time constant (s)
B13 = B2 * B6 * (1 - exp(-B1 / B12)) / 1000  # Polarization loss (V)
B14 = B10 - B11 - B13  # Terminal voltage (V)

print('Charge removed (Ah) = ', format(B8, '.8g'), sep='')
print('Remaining fraction = ', format(B9, '.8g'), sep='')
print('Relaxed voltage (V) = ', format(B10, '.8g'), sep='')
print('Instantaneous loss (V) = ', format(B11, '.8g'), sep='')
print('Time constant (s) = ', format(B12, '.8g'), sep='')
print('Polarization loss (V) = ', format(B13, '.8g'), sep='')
print('Terminal voltage (V) = ', format(B14, '.8g'), sep='')
