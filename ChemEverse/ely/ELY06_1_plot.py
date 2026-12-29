from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 0.01  # Total strength (mol/kg)
B2 = 4  # Closest approach (Å)
B3 = 1  # Charge magnitude (1)
B4 = 10  # Tracer per ion (µmol/kg)
B5 = sqrt(B1)  # Normalized root strength
B6 = 1 + 0.328 * B2 * B5  # Screening denominator
B7 = -0.509 * B3 ** 2 * B5 / B6  # Extended log coefficient
B8 = 10 ** B7  # Extended coefficient
B9 = -0.509 * B3 ** 2 * (B5 / (1 + B5) - 0.3 * B1)  # Davies log coefficient
B10 = 10 ** B9  # Davies coefficient
B11 = (B8 - B10) * B4  # Scaled activity gap

print('Normalized root strength = ', format(B5, '.8g'), sep='')
print('Screening denominator = ', format(B6, '.8g'), sep='')
print('Extended log coefficient = ', format(B7, '.8g'), sep='')
print('Extended coefficient = ', format(B8, '.8g'), sep='')
print('Davies log coefficient = ', format(B9, '.8g'), sep='')
print('Davies coefficient = ', format(B10, '.8g'), sep='')
print('Scaled activity gap = ', format(B11, '.8g'), sep='')

def response(B1):
    B5 = sqrt(B1)
    B6 = 1 + 0.328 * B2 * B5
    B7 = -0.509 * B3 ** 2 * B5 / B6
    B8 = 10 ** B7
    B9 = -0.509 * B3 ** 2 * (B5 / (1 + B5) - 0.3 * B1)
    B10 = 10 ** B9
    B11 = (B8 - B10) * B4
    return B11
xs = [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.055, 0.06, 0.065, 0.07, 0.075, 0.08, 0.085, 0.09, 0.095, 0.1, 0.105, 0.11, 0.115, 0.12, 0.125, 0.13, 0.135, 0.14, 0.145, 0.15, 0.155, 0.16, 0.165, 0.17, 0.175, 0.18, 0.185, 0.19, 0.195, 0.2, 0.205, 0.21, 0.215, 0.22, 0.225, 0.23, 0.235, 0.24, 0.245, 0.25, 0.255, 0.26, 0.265, 0.27, 0.275, 0.28, 0.285, 0.29, 0.295, 0.3]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Total strength (mol/kg)')
plt.ylabel('Scaled activity gap')
plt.tight_layout()
plt.show()
