from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 0  # Recycle ratio
B2 = 1  # Area (m²)
B3 = 20  # Transfer velocity (µm/s)
B4 = 10  # Fresh flow (mL/s)
B5 = 40  # Fresh feed (mol/m³)
B6 = (1 + B1) * B4  # Channel flow (mL/s)
B7 = exp(-B3 * B2 / B6)  # Pass retention
B8 = B5 / (1 + B1 * (1 - B7))  # Mixed inlet (mol/m³)
B9 = B7 * B8  # Product (mol/m³)
B10 = 100 * (1 - B9 / B5)  # Overall conversion (%)
B11 = 96485 * B3 * B8 / 1000000  # Inlet current density (A/m²)
B12 = 96485 * B4 * (B5 - B9) / 1000000  # Net target current (A)

print('Channel flow (mL/s) = ', format(B6, '.8g'), sep='')
print('Pass retention = ', format(B7, '.8g'), sep='')
print('Mixed inlet (mol/m³) = ', format(B8, '.8g'), sep='')
print('Product (mol/m³) = ', format(B9, '.8g'), sep='')
print('Overall conversion (%) = ', format(B10, '.8g'), sep='')
print('Inlet current density (A/m²) = ', format(B11, '.8g'), sep='')
print('Net target current (A) = ', format(B12, '.8g'), sep='')

def response(B1):
    B6 = (1 + B1) * B4
    B7 = exp(-B3 * B2 / B6)
    B8 = B5 / (1 + B1 * (1 - B7))
    B9 = B7 * B8
    B10 = 100 * (1 - B9 / B5)
    B11 = 96485 * B3 * B8 / 1000000
    B12 = 96485 * B4 * (B5 - B9) / 1000000
    return B9
xs = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Recycle ratio')
plt.ylabel('Product (mol/m³)')
plt.tight_layout()
plt.show()
