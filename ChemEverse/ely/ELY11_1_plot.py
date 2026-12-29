from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 1.1  # Acid total (µmol/L)
B2 = 1.0  # Base total (µmol/L)
B3 = 14.0  # Water pKw
B4 = 0.8  # Shared activity coefficient
B5 = B1 - B2  # Signed acid excess (µmol/L)
B6 = 10 ** (12 - B3) / B4 ** 2  # Water concentration product ((µmol/L)²)
B7 = sqrt(B5 ** 2 + 4 * B6)  # Root separation (µmol/L)
B8 = max(B5, 0) + 2 * B6 / (B7 + abs(B5))  # Hydrogen ion (µmol/L)
B9 = B6 / B8  # Hydroxide ion (µmol/L)
B10 = 6 - log10(B4 * B8)  # Activity pH

print('Signed acid excess (µmol/L) = ', format(B5, '.8g'), sep='')
print('Water concentration product ((µmol/L)²) = ', format(B6, '.8g'), sep='')
print('Root separation (µmol/L) = ', format(B7, '.8g'), sep='')
print('Hydrogen ion (µmol/L) = ', format(B8, '.8g'), sep='')
print('Hydroxide ion (µmol/L) = ', format(B9, '.8g'), sep='')
print('Activity pH = ', format(B10, '.8g'), sep='')

def response(B1):
    B5 = B1 - B2
    B6 = 10 ** (12 - B3) / B4 ** 2
    B7 = sqrt(B5 ** 2 + 4 * B6)
    B8 = max(B5, 0) + 2 * B6 / (B7 + abs(B5))
    B9 = B6 / B8
    B10 = 6 - log10(B4 * B8)
    return B10
xs = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0, 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7, 5.8, 5.9, 6.0, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 6.8, 6.9, 7.0, 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8, 7.9, 8.0, 8.1, 8.2, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 8.9, 9.0, 9.1, 9.2, 9.3, 9.4, 9.5, 9.6, 9.7, 9.8, 9.9, 10.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Acid total (µmol/L)')
plt.ylabel('Activity pH')
plt.tight_layout()
plt.show()
