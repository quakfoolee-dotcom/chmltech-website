from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 10  # Stack current (A)
B2 = 10  # Water transfer (%)
B3 = 10  # Cell pairs
B4 = 90  # Net efficiency (%)
B5 = 50  # Each feed (mL/s)
B6 = 100  # Feed salt (mol/m³)
B7 = B5 * B6 / 1000  # Feed salt rate (mmol/s)
B8 = B1 * B3 * B4 * 10 / 96485  # Transferred salt (mmol/s)
B9 = B5 * (1 - B2 / 100)  # Diluate flow (mL/s)
B10 = B5 * (1 + B2 / 100)  # Concentrate flow (mL/s)
B11 = 100 * B8 / B7  # Salt removal (%)
B12 = 1000 * (B7 + B8) / B10  # Concentrate salt (mol/m³)
B13 = 1000 * (B7 - B8) / B9  # Diluate salt (mol/m³)

print('Feed salt rate (mmol/s) = ', format(B7, '.8g'), sep='')
print('Transferred salt (mmol/s) = ', format(B8, '.8g'), sep='')
print('Diluate flow (mL/s) = ', format(B9, '.8g'), sep='')
print('Concentrate flow (mL/s) = ', format(B10, '.8g'), sep='')
print('Salt removal (%) = ', format(B11, '.8g'), sep='')
print('Concentrate salt (mol/m³) = ', format(B12, '.8g'), sep='')
print('Diluate salt (mol/m³) = ', format(B13, '.8g'), sep='')

def response(B1):
    B7 = B5 * B6 / 1000
    B8 = B1 * B3 * B4 * 10 / 96485
    B9 = B5 * (1 - B2 / 100)
    B10 = B5 * (1 + B2 / 100)
    B11 = 100 * B8 / B7
    B12 = 1000 * (B7 + B8) / B10
    B13 = 1000 * (B7 - B8) / B9
    return B13
xs = [1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0, 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7, 5.8, 5.9, 6.0, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 6.8, 6.9, 7.0, 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8, 7.9, 8.0, 8.1, 8.2, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 8.9, 9.0, 9.1, 9.2, 9.3, 9.4, 9.5, 9.6, 9.7, 9.8, 9.9, 10.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Stack current (A)')
plt.ylabel('Diluate salt (mol/m³)')
plt.tight_layout()
plt.show()
