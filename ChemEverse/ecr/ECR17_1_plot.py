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

def response(B1):
    B8 = B2 * B1 / 3600
    B9 = B3 / 100 - B8 / B4
    B10 = 3.2 + 0.8 * B9
    B11 = B5 * B2 / 1000
    B12 = B6 * B7 / 1000
    B13 = B2 * B6 * (1 - exp(-B1 / B12)) / 1000
    B14 = B10 - B11 - B13
    return B14
xs = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Pulse duration (s)')
plt.ylabel('Terminal voltage (V)')
plt.tight_layout()
plt.show()
