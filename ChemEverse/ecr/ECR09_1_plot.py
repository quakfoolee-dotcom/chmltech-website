from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 1  # Activation (mΩ m²)
B2 = 26  # Film limit (A/m²)
B3 = 5  # Near gap (mm)
B4 = 5  # Conductivity (S/m)
B5 = 2  # Drive (mV)
B6 = B3 / B4  # Near liquid resistance (mΩ m²)
B7 = (2 * B6 + B1) / (B6 + B1)  # Secondary ratio
B8 = 8314 * 300 / (96485 * B2)  # Film slope (mΩ m²)
B9 = B5 / (B6 + B1 + B8)  # Near current (A/m²)
B10 = B5 / (2 * B6 + B1 + B8)  # Far current (A/m²)
B11 = 100 * B9 / B2  # Near utilization (%)
B12 = B9 / B10  # Tertiary ratio estimate

print('Near liquid resistance (mΩ m²) = ', format(B6, '.8g'), sep='')
print('Secondary ratio = ', format(B7, '.8g'), sep='')
print('Film slope (mΩ m²) = ', format(B8, '.8g'), sep='')
print('Near current (A/m²) = ', format(B9, '.8g'), sep='')
print('Far current (A/m²) = ', format(B10, '.8g'), sep='')
print('Near utilization (%) = ', format(B11, '.8g'), sep='')
print('Tertiary ratio estimate = ', format(B12, '.8g'), sep='')

def response(B1):
    B6 = B3 / B4
    B7 = (2 * B6 + B1) / (B6 + B1)
    B8 = 8314 * 300 / (96485 * B2)
    B9 = B5 / (B6 + B1 + B8)
    B10 = B5 / (2 * B6 + B1 + B8)
    B11 = 100 * B9 / B2
    B12 = B9 / B10
    return B12
xs = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0, 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7, 5.8, 5.9, 6.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Activation (mΩ m²)')
plt.ylabel('Tertiary ratio estimate')
plt.tight_layout()
plt.show()
