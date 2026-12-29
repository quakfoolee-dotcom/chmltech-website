from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 2  # Log₁₀ frequency relative to 1 Hz
B2 = 20  # Branch resistance (Ω)
B3 = 2  # Series resistance (Ω)
B4 = 100  # Capacitance (µF)
B5 = 10 ** B1  # Frequency (Hz)
B6 = B2 * B4 / 1000000  # Time constant (s)
B7 = 6.283185307179586 * B5 * B6  # Reduced frequency
B8 = 1 + B7 ** 2  # Common denominator
B9 = B3 + B2 / B8  # Real component (Ω)
B10 = B2 * B7 / B8  # Negative imaginary (Ω)
B11 = sqrt(B9 ** 2 + B10 ** 2)  # Impedance magnitude (Ω)

print('Frequency (Hz) = ', format(B5, '.8g'), sep='')
print('Time constant (s) = ', format(B6, '.8g'), sep='')
print('Reduced frequency = ', format(B7, '.8g'), sep='')
print('Common denominator = ', format(B8, '.8g'), sep='')
print('Real component (Ω) = ', format(B9, '.8g'), sep='')
print('Negative imaginary (Ω) = ', format(B10, '.8g'), sep='')
print('Impedance magnitude (Ω) = ', format(B11, '.8g'), sep='')
