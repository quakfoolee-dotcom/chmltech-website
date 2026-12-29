from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 0.75  # AX fraction (1)
B2 = 0.5  # Salt molality (mol/kg)
B3 = 0.2  # M–X coefficient (kg/mol)
B4 = -0.04  # M–Y coefficient (kg/mol)
B5 = B1 * B2  # X molality (mol/kg)
B6 = B2 - B5  # Y molality (mol/kg)
B7 = sqrt(B2)  # Root strength
B8 = -4 * 0.509 * B7 / (1 + 1.5 * B7)  # Screening term
B9 = B3 * B5 + B4 * B6  # Specific correction
B10 = B8 + B9  # Log coefficient
B11 = 10 ** B10  # Tracer coefficient
B12 = B11 / 10 ** (B8 + B4 * B2)  # Ratio to AY bath

print('X molality (mol/kg) = ', format(B5, '.8g'), sep='')
print('Y molality (mol/kg) = ', format(B6, '.8g'), sep='')
print('Root strength = ', format(B7, '.8g'), sep='')
print('Screening term = ', format(B8, '.8g'), sep='')
print('Specific correction = ', format(B9, '.8g'), sep='')
print('Log coefficient = ', format(B10, '.8g'), sep='')
print('Tracer coefficient = ', format(B11, '.8g'), sep='')
print('Ratio to AY bath = ', format(B12, '.8g'), sep='')

def response(B1):
    B5 = B1 * B2
    B6 = B2 - B5
    B7 = sqrt(B2)
    B8 = -4 * 0.509 * B7 / (1 + 1.5 * B7)
    B9 = B3 * B5 + B4 * B6
    B10 = B8 + B9
    B11 = 10 ** B10
    B12 = B11 / 10 ** (B8 + B4 * B2)
    return B12
xs = [0.0, 0.025, 0.05, 0.075, 0.1, 0.125, 0.15, 0.175, 0.2, 0.225, 0.25, 0.275, 0.3, 0.325, 0.35, 0.375, 0.4, 0.425, 0.45, 0.475, 0.5, 0.525, 0.55, 0.575, 0.6, 0.625, 0.65, 0.675, 0.7, 0.725, 0.75, 0.775, 0.8, 0.825, 0.85, 0.875, 0.9, 0.925, 0.95, 0.975, 1.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('AX fraction (1)')
plt.ylabel('Ratio to AY bath')
plt.tight_layout()
plt.show()
