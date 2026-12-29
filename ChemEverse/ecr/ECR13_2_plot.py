from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 10  # Gas void (%)
B2 = 15  # Blocked area (%)
B3 = 1000  # Current density (A/m²)
B4 = 2  # Gap (mm)
B5 = 20  # Conductivity (S/m)
B6 = 120  # Tafel slope (mV/decade)
B7 = B3 / (1 - B2 / 100)  # Wetted density (A/m²)
B8 = B5 * (1 - B1 / 100) ** 1.5  # Effective conductivity (S/m)
B9 = B3 * B4 / B5  # Clear gap drop (mV)
B10 = B3 * B4 / B8  # Bubbly gap drop (mV)
B11 = B10 - B9  # Extra gap drop (mV)
B12 = B6 * log10(B7 / B3)  # Extra activation (mV)
B13 = B11 + B12  # Combined penalty (mV)

print('Wetted density (A/m²) = ', format(B7, '.8g'), sep='')
print('Effective conductivity (S/m) = ', format(B8, '.8g'), sep='')
print('Clear gap drop (mV) = ', format(B9, '.8g'), sep='')
print('Bubbly gap drop (mV) = ', format(B10, '.8g'), sep='')
print('Extra gap drop (mV) = ', format(B11, '.8g'), sep='')
print('Extra activation (mV) = ', format(B12, '.8g'), sep='')
print('Combined penalty (mV) = ', format(B13, '.8g'), sep='')

def response(B1):
    B7 = B3 / (1 - B2 / 100)
    B8 = B5 * (1 - B1 / 100) ** 1.5
    B9 = B3 * B4 / B5
    B10 = B3 * B4 / B8
    B11 = B10 - B9
    B12 = B6 * log10(B7 / B3)
    B13 = B11 + B12
    return B13
xs = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Gas void (%)')
plt.ylabel('Combined penalty (mV)')
plt.tight_layout()
plt.show()
