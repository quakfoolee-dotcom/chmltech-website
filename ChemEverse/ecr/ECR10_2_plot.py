from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 64  # Cells
B2 = 1  # Area (m²)
B3 = 20  # Film velocity (µm/s)
B4 = 20  # Surface velocity (µm/s)
B5 = 10  # Flow (mL/s)
B6 = 100  # Feed (mol/m³)
B7 = B3 * B4 / (B3 + B4)  # Overall velocity (µm/s)
B8 = B7 * B2 / B5  # Transfer number
B9 = B6 * exp(-B8)  # Exact outlet (mol/m³)
B10 = 1 / (1 + B8 / B1)  # Cell retention
B11 = B6 * B10 ** B1  # Numerical outlet (mol/m³)
B12 = 96485 * B5 * (B6 - B11) / 1000000  # Numerical current (A)
B13 = 100 * (B11 / B9 - 1)  # Relative outlet error (%)

print('Overall velocity (µm/s) = ', format(B7, '.8g'), sep='')
print('Transfer number = ', format(B8, '.8g'), sep='')
print('Exact outlet (mol/m³) = ', format(B9, '.8g'), sep='')
print('Cell retention = ', format(B10, '.8g'), sep='')
print('Numerical outlet (mol/m³) = ', format(B11, '.8g'), sep='')
print('Numerical current (A) = ', format(B12, '.8g'), sep='')
print('Relative outlet error (%) = ', format(B13, '.8g'), sep='')

def response(B1):
    B7 = B3 * B4 / (B3 + B4)
    B8 = B7 * B2 / B5
    B9 = B6 * exp(-B8)
    B10 = 1 / (1 + B8 / B1)
    B11 = B6 * B10 ** B1
    B12 = 96485 * B5 * (B6 - B11) / 1000000
    B13 = 100 * (B11 / B9 - 1)
    return B13
xs = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Cells')
plt.ylabel('Relative outlet error (%)')
plt.tight_layout()
plt.show()
