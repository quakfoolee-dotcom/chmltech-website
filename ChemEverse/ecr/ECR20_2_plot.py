from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 21  # Installed area (m²)
B2 = 10  # Throughput (L/min)
B3 = 1.386  # Nominal transfer (L/min/m²)
B4 = 20  # Transfer loss (%)
B5 = 100  # Feed copper (mg/L)
B6 = 90  # Current efficiency (%)
B7 = 2  # DC voltage (V)
B8 = B3 * (1 - B4 / 100)  # Effective transfer (L/(min·m²))
B9 = B8 * B1 / B2  # Effective exposure
B10 = B5 * exp(-B9)  # Outlet copper (mg/L)
B11 = (B5 - B10) * B2 * 60 / 1000  # Copper recovered (g/h)
B12 = B11 / 63.546  # Copper amount rate (mol/h)
B13 = B12 * 192970 / 3600  # Copper current (A)
B14 = B13 * 100 / B6  # Total supply current (A)
B15 = B14 * B7  # DC demand (W)
B16 = B15 / 60 / B2  # Specific electricity (kWh/m³)

print('Effective transfer (L/(min·m²)) = ', format(B8, '.8g'), sep='')
print('Effective exposure = ', format(B9, '.8g'), sep='')
print('Outlet copper (mg/L) = ', format(B10, '.8g'), sep='')
print('Copper recovered (g/h) = ', format(B11, '.8g'), sep='')
print('Copper amount rate (mol/h) = ', format(B12, '.8g'), sep='')
print('Copper current (A) = ', format(B13, '.8g'), sep='')
print('Total supply current (A) = ', format(B14, '.8g'), sep='')
print('DC demand (W) = ', format(B15, '.8g'), sep='')
print('Specific electricity (kWh/m³) = ', format(B16, '.8g'), sep='')

def response(B1):
    B8 = B3 * (1 - B4 / 100)
    B9 = B8 * B1 / B2
    B10 = B5 * exp(-B9)
    B11 = (B5 - B10) * B2 * 60 / 1000
    B12 = B11 / 63.546
    B13 = B12 * 192970 / 3600
    B14 = B13 * 100 / B6
    B15 = B14 * B7
    B16 = B15 / 60 / B2
    return B16
xs = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Installed area (m²)')
plt.ylabel('Specific electricity (kWh/m³)')
plt.tight_layout()
plt.show()
