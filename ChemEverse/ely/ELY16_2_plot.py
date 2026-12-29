from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 60.0  # Bath salt (mmol/L)
B2 = 30.0  # Fixed sites (mmol)
B3 = 2.0  # Pore water (L)
B4 = 298.0  # Temperature (K)
B5 = B2 / B3  # Fixed charge density (mmol/L)
B6 = sqrt(B5 ** 2 + 4 * B1 ** 2)  # Total mobile ions (mmol/L)
B7 = (B6 + B5) / 2  # Counterion (mmol/L)
B8 = B1 ** 2 / B7  # Co-ion (mmol/L)
B9 = 100 * B8 / B1  # Co-ion partition (%)
B10 = -1000 * 8.314462618 * B4 / 96485.33212 * log(B7 / B1)  # Donnan potential (mV)
B11 = 8.314462618 * B4 * (B6 - 2 * B1) / 1000  # Ionic pressure term (kPa)

print('Fixed charge density (mmol/L) = ', format(B5, '.8g'), sep='')
print('Total mobile ions (mmol/L) = ', format(B6, '.8g'), sep='')
print('Counterion (mmol/L) = ', format(B7, '.8g'), sep='')
print('Co-ion (mmol/L) = ', format(B8, '.8g'), sep='')
print('Co-ion partition (%) = ', format(B9, '.8g'), sep='')
print('Donnan potential (mV) = ', format(B10, '.8g'), sep='')
print('Ionic pressure term (kPa) = ', format(B11, '.8g'), sep='')

def response(B1):
    B5 = B2 / B3
    B6 = sqrt(B5 ** 2 + 4 * B1 ** 2)
    B7 = (B6 + B5) / 2
    B8 = B1 ** 2 / B7
    B9 = 100 * B8 / B1
    B10 = -1000 * 8.314462618 * B4 / 96485.33212 * log(B7 / B1)
    B11 = 8.314462618 * B4 * (B6 - 2 * B1) / 1000
    return B10
xs = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0, 20.0, 21.0, 22.0, 23.0, 24.0, 25.0, 26.0, 27.0, 28.0, 29.0, 30.0, 31.0, 32.0, 33.0, 34.0, 35.0, 36.0, 37.0, 38.0, 39.0, 40.0, 41.0, 42.0, 43.0, 44.0, 45.0, 46.0, 47.0, 48.0, 49.0, 50.0, 51.0, 52.0, 53.0, 54.0, 55.0, 56.0, 57.0, 58.0, 59.0, 60.0, 61.0, 62.0, 63.0, 64.0, 65.0, 66.0, 67.0, 68.0, 69.0, 70.0, 71.0, 72.0, 73.0, 74.0, 75.0, 76.0, 77.0, 78.0, 79.0, 80.0, 81.0, 82.0, 83.0, 84.0, 85.0, 86.0, 87.0, 88.0, 89.0, 90.0, 91.0, 92.0, 93.0, 94.0, 95.0, 96.0, 97.0, 98.0, 99.0, 100.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Bath salt (mmol/L)')
plt.ylabel('Donnan potential (mV)')
plt.tight_layout()
plt.show()
