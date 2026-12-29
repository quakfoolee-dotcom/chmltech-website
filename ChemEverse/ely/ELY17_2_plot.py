from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 5.0  # Wash volume (diavolumes)
B2 = 0.5  # Salt B passage (1)
B3 = 0.9  # Salt A passage (1)
B4 = 2.0  # Initial B (mmol/L)
B5 = 100 * B1  # Make-up water (L)
B6 = 12 * exp(-B3 * B1)  # Salt A remaining (mmol/L)
B7 = B4 * exp(-B2 * B1)  # Salt B remaining (mmol/L)
B8 = 100 * B6  # Contribution of A (µS/cm)
B9 = 50 * B7  # Contribution of B (µS/cm)
B10 = B8 + B9  # Net conductivity (µS/cm)
B11 = (B3 * B8 + B2 * B9) / B10  # Apparent passage

print('Make-up water (L) = ', format(B5, '.8g'), sep='')
print('Salt A remaining (mmol/L) = ', format(B6, '.8g'), sep='')
print('Salt B remaining (mmol/L) = ', format(B7, '.8g'), sep='')
print('Contribution of A (µS/cm) = ', format(B8, '.8g'), sep='')
print('Contribution of B (µS/cm) = ', format(B9, '.8g'), sep='')
print('Net conductivity (µS/cm) = ', format(B10, '.8g'), sep='')
print('Apparent passage = ', format(B11, '.8g'), sep='')

def response(B1):
    B5 = 100 * B1
    B6 = 12 * exp(-B3 * B1)
    B7 = B4 * exp(-B2 * B1)
    B8 = 100 * B6
    B9 = 50 * B7
    B10 = B8 + B9
    B11 = (B3 * B8 + B2 * B9) / B10
    return B11
xs = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0, 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7, 5.8, 5.9, 6.0, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 6.8, 6.9, 7.0, 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8, 7.9, 8.0, 8.1, 8.2, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 8.9, 9.0, 9.1, 9.2, 9.3, 9.4, 9.5, 9.6, 9.7, 9.8, 9.9, 10.0, 10.1, 10.2, 10.3, 10.4, 10.5, 10.6, 10.7, 10.8, 10.9, 11.0, 11.1, 11.2, 11.3, 11.4, 11.5, 11.6, 11.7, 11.8, 11.9, 12.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Wash volume (diavolumes)')
plt.ylabel('Apparent passage')
plt.tight_layout()
plt.show()
