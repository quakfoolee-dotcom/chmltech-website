from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 0.04  # Final molality (mol/kg)
B2 = 0.6  # Linear coefficient B (1)
B3 = 0.02  # Reference salt (mol)
B4 = 0.96  # Reference coefficient (1)
B5 = sqrt(B1 / 1)  # Root of normalized molality
B6 = -1.17 * B5 + B2 * B1  # Log mean coefficient
B7 = exp(B6)  # Mean coefficient
B8 = 1 - 0.39 * B5 + B2 * B1 / 2  # Osmotic coefficient
B9 = exp(-2 * 0.01801528 * B1 * B8)  # Water activity
B10 = B1 * B8 / B4  # Reference molality (mol/kg)
B11 = B3 / B10  # Reference water mass (kg)

print('Root of normalized molality = ', format(B5, '.8g'), sep='')
print('Log mean coefficient = ', format(B6, '.8g'), sep='')
print('Mean coefficient = ', format(B7, '.8g'), sep='')
print('Osmotic coefficient = ', format(B8, '.8g'), sep='')
print('Water activity = ', format(B9, '.8g'), sep='')
print('Reference molality (mol/kg) = ', format(B10, '.8g'), sep='')
print('Reference water mass (kg) = ', format(B11, '.8g'), sep='')

def response(B1):
    B5 = sqrt(B1 / 1)
    B6 = -1.17 * B5 + B2 * B1
    B7 = exp(B6)
    B8 = 1 - 0.39 * B5 + B2 * B1 / 2
    B9 = exp(-2 * 0.01801528 * B1 * B8)
    B10 = B1 * B8 / B4
    B11 = B3 / B10
    return B11
xs = [0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11, 0.12, 0.13, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.2, 0.21, 0.22, 0.23, 0.24, 0.25, 0.26, 0.27, 0.28, 0.29, 0.3, 0.31, 0.32, 0.33, 0.34, 0.35, 0.36, 0.37, 0.38, 0.39, 0.4, 0.41, 0.42, 0.43, 0.44, 0.45, 0.46, 0.47, 0.48, 0.49, 0.5]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Final molality (mol/kg)')
plt.ylabel('Reference water mass (kg)')
plt.tight_layout()
plt.show()
