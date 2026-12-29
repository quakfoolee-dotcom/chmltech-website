from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 50  # Upper density (A/m²)
B2 = 100  # Limit (A/m²)
B3 = 100  # Measured rise (mV)
B4 = 0.25  # Series resistance (mΩ m²)
B5 = B4 * (B1 - 10)  # Extra solution loss (mV)
B6 = B3 - B5  # Corrected rise (mV)
B7 = 10 / (1 - 10 / B2)  # Lower kinetic density (A/m²)
B8 = B1 / (1 - B1 / B2)  # Upper kinetic density (A/m²)
B9 = log10(B8 / B7)  # Log interval (decades)
B10 = B6 / B9  # Anodic slope (mV/decade)
B11 = 1000 * 8.314 * 300 * log(10) / (96485 * B10)  # Apparent coefficient

print('Extra solution loss (mV) = ', format(B5, '.8g'), sep='')
print('Corrected rise (mV) = ', format(B6, '.8g'), sep='')
print('Lower kinetic density (A/m²) = ', format(B7, '.8g'), sep='')
print('Upper kinetic density (A/m²) = ', format(B8, '.8g'), sep='')
print('Log interval (decades) = ', format(B9, '.8g'), sep='')
print('Anodic slope (mV/decade) = ', format(B10, '.8g'), sep='')
print('Apparent coefficient = ', format(B11, '.8g'), sep='')

def response(B1):
    B5 = B4 * (B1 - 10)
    B6 = B3 - B5
    B7 = 10 / (1 - 10 / B2)
    B8 = B1 / (1 - B1 / B2)
    B9 = log10(B8 / B7)
    B10 = B6 / B9
    B11 = 1000 * 8.314 * 300 * log(10) / (96485 * B10)
    return B11
xs = [20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Upper density (A/m²)')
plt.ylabel('Apparent coefficient')
plt.tight_layout()
plt.show()
