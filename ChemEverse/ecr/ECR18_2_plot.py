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

def response(B1):
    B5 = 10 ** B1
    B6 = B2 * B4 / 1000000
    B7 = 6.283185307179586 * B5 * B6
    B8 = 1 + B7 ** 2
    B9 = B3 + B2 / B8
    B10 = B2 * B7 / B8
    B11 = sqrt(B9 ** 2 + B10 ** 2)
    return B11
xs = [-1.0, -0.9, -0.8, -0.7, -0.6, -0.5, -0.4, -0.3, -0.2, -0.1, 0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Log₁₀ frequency relative to 1 Hz')
plt.ylabel('Impedance magnitude (Ω)')
plt.tight_layout()
plt.show()
