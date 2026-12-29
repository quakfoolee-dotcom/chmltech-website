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

def response(B1):
    B6 = 10 * B1 * B3
    B7 = 10 * B1 * 1.48
    B8 = B6 - B7
    B9 = 1000 * B4 / B2
    B10 = B8 / B2
    B11 = B10 * (1 - exp(-60 * B5 / B9))
    return B11
xs = [100, 105, 110, 115, 120, 125, 130, 135, 140, 145, 150, 155, 160, 165, 170, 175, 180, 185, 190, 195, 200, 205, 210, 215, 220, 225, 230, 235, 240, 245, 250, 255, 260, 265, 270, 275, 280, 285, 290, 295, 300]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Stack current (A)')
plt.ylabel('Bulk rise (K)')
plt.tight_layout()
plt.show()
