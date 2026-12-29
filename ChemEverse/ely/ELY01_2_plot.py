from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 10  # Analytical salt (mmol/L)
B2 = 50  # Paired fraction (%)
B3 = 300  # Temperature (K)
B4 = 1  # Solution volume (L)
B5 = B1 * B4  # Analytical amount (mmol)
B6 = B5 * B2 / 100  # Neutral pairs (mmol)
B7 = B5 - B6  # Each free ion (mmol)
B8 = 2 * B7 + B6  # Independent entities (mmol)
B9 = B8 / B4  # Entity concentration (mmol/L)
B10 = B8 / B5  # Apparent factor
B11 = 8.314462618 * B3 * B9 / 1000  # Osmotic pressure (kPa)

print('Analytical amount (mmol) = ', format(B5, '.8g'), sep='')
print('Neutral pairs (mmol) = ', format(B6, '.8g'), sep='')
print('Each free ion (mmol) = ', format(B7, '.8g'), sep='')
print('Independent entities (mmol) = ', format(B8, '.8g'), sep='')
print('Entity concentration (mmol/L) = ', format(B9, '.8g'), sep='')
print('Apparent factor = ', format(B10, '.8g'), sep='')
print('Osmotic pressure (kPa) = ', format(B11, '.8g'), sep='')

def response(B1):
    B5 = B1 * B4
    B6 = B5 * B2 / 100
    B7 = B5 - B6
    B8 = 2 * B7 + B6
    B9 = B8 / B4
    B10 = B8 / B5
    B11 = 8.314462618 * B3 * B9 / 1000
    return B11
xs = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0, 10.5, 11.0, 11.5, 12.0, 12.5, 13.0, 13.5, 14.0, 14.5, 15.0, 15.5, 16.0, 16.5, 17.0, 17.5, 18.0, 18.5, 19.0, 19.5, 20.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Analytical salt (mmol/L)')
plt.ylabel('Osmotic pressure (kPa)')
plt.tight_layout()
plt.show()
