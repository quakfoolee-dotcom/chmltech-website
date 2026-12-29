from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 250  # Stack current (A)
B2 = 50  # Conductance (W/K)
B3 = 1.88  # Cell voltage (V)
B4 = 48  # Heat capacity (kJ/K)
B5 = 20  # Elapsed time (min)
B6 = 10 * B1 * B3  # Electrical input (W)
B7 = 10 * B1 * 1.48  # Chemical enthalpy rate (W)
B8 = B6 - B7  # Thermal source (W)
B9 = 1000 * B4 / B2  # Time constant (s)
B10 = B8 / B2  # Steady rise (K)
B11 = B10 * (1 - exp(-60 * B5 / B9))  # Bulk rise (K)

print('Electrical input (W) = ', format(B6, '.8g'), sep='')
print('Chemical enthalpy rate (W) = ', format(B7, '.8g'), sep='')
print('Thermal source (W) = ', format(B8, '.8g'), sep='')
print('Time constant (s) = ', format(B9, '.8g'), sep='')
print('Steady rise (K) = ', format(B10, '.8g'), sep='')
print('Bulk rise (K) = ', format(B11, '.8g'), sep='')
