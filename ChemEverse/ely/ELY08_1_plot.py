from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 2  # Salt molality (mol/kg)
B2 = 0.08  # β₀ (kg/mol)
B3 = 0.26  # β₁ (kg/mol)
B4 = 0.002  # Cφ (kg²/mol²)
B5 = sqrt(B1)  # Root strength
B6 = exp(-2 * B5)  # Decay factor
B7 = -0.392 * B5 / (1 + 1.2 * B5)  # Screening term
B8 = B2 + B3 * B6  # Binary interaction (kg/mol)
B9 = 1 + B7 + B1 * B8 + B4 * B1 ** 2  # Osmotic coefficient
B10 = -2 * 0.392 / 1.2 * log(1 + 1.2 * B5)  # Screening integral
B11 = B2 * B1 + B3 / 2 * (1 - (1 + 2 * B5) * B6) + B4 * B1 ** 2 / 2  # Interaction integral
B12 = B9 - 1 + B10 + B11  # Log mean coefficient
B13 = exp(B12)  # Mean coefficient
B14 = exp(-2 * 0.018015 * B1 * B9)  # Water activity

print('Root strength = ', format(B5, '.8g'), sep='')
print('Decay factor = ', format(B6, '.8g'), sep='')
print('Screening term = ', format(B7, '.8g'), sep='')
print('Binary interaction (kg/mol) = ', format(B8, '.8g'), sep='')
print('Osmotic coefficient = ', format(B9, '.8g'), sep='')
print('Screening integral = ', format(B10, '.8g'), sep='')
print('Interaction integral = ', format(B11, '.8g'), sep='')
print('Log mean coefficient = ', format(B12, '.8g'), sep='')
print('Mean coefficient = ', format(B13, '.8g'), sep='')
print('Water activity = ', format(B14, '.8g'), sep='')

def response(B1):
    B5 = sqrt(B1)
    B6 = exp(-2 * B5)
    B7 = -0.392 * B5 / (1 + 1.2 * B5)
    B8 = B2 + B3 * B6
    B9 = 1 + B7 + B1 * B8 + B4 * B1 ** 2
    B10 = -2 * 0.392 / 1.2 * log(1 + 1.2 * B5)
    B11 = B2 * B1 + B3 / 2 * (1 - (1 + 2 * B5) * B6) + B4 * B1 ** 2 / 2
    B12 = B9 - 1 + B10 + B11
    B13 = exp(B12)
    B14 = exp(-2 * 0.018015 * B1 * B9)
    return B14
xs = [0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.35, 1.4, 1.45, 1.5, 1.55, 1.6, 1.65, 1.7, 1.75, 1.8, 1.85, 1.9, 1.95, 2.0, 2.05, 2.1, 2.15, 2.2, 2.25, 2.3, 2.35, 2.4, 2.45, 2.5, 2.55, 2.6, 2.65, 2.7, 2.75, 2.8, 2.85, 2.9, 2.95, 3.0, 3.05, 3.1, 3.15, 3.2, 3.25, 3.3, 3.35, 3.4, 3.45, 3.5, 3.55, 3.6, 3.65, 3.7, 3.75, 3.8, 3.85, 3.9, 3.95, 4.0, 4.05, 4.1, 4.15, 4.2, 4.25, 4.3, 4.35, 4.4, 4.45, 4.5, 4.55, 4.6, 4.65, 4.7, 4.75, 4.8, 4.85, 4.9, 4.95, 5.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Salt molality (mol/kg)')
plt.ylabel('Water activity')
plt.tight_layout()
plt.show()
