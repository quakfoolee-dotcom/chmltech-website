from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 10  # Time (thousand h)
B2 = 200  # Cell count
B3 = 3  # Mean slope (µV/h)
B4 = 2  # Individual spread (µV/h)
B5 = 1.5  # Shared spread (µV/h)
B6 = 1800  # Initial voltage (mV)
B7 = B6 + B1 * B3  # Expected cell voltage (mV)
B8 = B4 / sqrt(B2)  # Independent mean spread (µV/h)
B9 = sqrt(B5 ** 2 + B8 ** 2)  # Combined slope spread (µV/h)
B10 = B1 * B9  # Voltage spread (mV)
B11 = B7 + 1.645 * B10  # Upper mean voltage (mV)
B12 = B2 * B11 / 1000  # Upper stack voltage (V)

print('Expected cell voltage (mV) = ', format(B7, '.8g'), sep='')
print('Independent mean spread (µV/h) = ', format(B8, '.8g'), sep='')
print('Combined slope spread (µV/h) = ', format(B9, '.8g'), sep='')
print('Voltage spread (mV) = ', format(B10, '.8g'), sep='')
print('Upper mean voltage (mV) = ', format(B11, '.8g'), sep='')
print('Upper stack voltage (V) = ', format(B12, '.8g'), sep='')

def response(B1):
    B7 = B6 + B1 * B3
    B8 = B4 / sqrt(B2)
    B9 = sqrt(B5 ** 2 + B8 ** 2)
    B10 = B1 * B9
    B11 = B7 + 1.645 * B10
    B12 = B2 * B11 / 1000
    return B11
xs = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0, 10.5, 11.0, 11.5, 12.0, 12.5, 13.0, 13.5, 14.0, 14.5, 15.0, 15.5, 16.0, 16.5, 17.0, 17.5, 18.0, 18.5, 19.0, 19.5, 20.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Time (thousand h)')
plt.ylabel('Upper mean voltage (mV)')
plt.tight_layout()
plt.show()
