from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = -40  # Right minus left (mV)
B2 = 10  # Activity ratio R/L
B3 = 300  # Temperature (K)
B4 = B1 / 1000  # Potential difference (V)
B5 = 8.314 * B3 * log(B2)  # Chemical work (J/mol)
B6 = 96485 * B4  # Electrical work (J/mol)
B7 = -1000 * B5 / 96485  # Reversal potential (mV)
B8 = B5 + B6  # Transfer energy (J/mol)

print('Potential difference (V) = ', format(B4, '.8g'), sep='')
print('Chemical work (J/mol) = ', format(B5, '.8g'), sep='')
print('Electrical work (J/mol) = ', format(B6, '.8g'), sep='')
print('Reversal potential (mV) = ', format(B7, '.8g'), sep='')
print('Transfer energy (J/mol) = ', format(B8, '.8g'), sep='')

def response(B1):
    B4 = B1 / 1000
    B5 = 8.314 * B3 * log(B2)
    B6 = 96485 * B4
    B7 = -1000 * B5 / 96485
    B8 = B5 + B6
    return B8
xs = [-100, -98, -96, -94, -92, -90, -88, -86, -84, -82, -80, -78, -76, -74, -72, -70, -68, -66, -64, -62, -60, -58, -56, -54, -52, -50, -48, -46, -44, -42, -40, -38, -36, -34, -32, -30, -28, -26, -24, -22, -20, -18, -16, -14, -12, -10, -8, -6, -4, -2, 0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Right minus left (mV)')
plt.ylabel('Transfer energy (J/mol)')
plt.tight_layout()
plt.show()
