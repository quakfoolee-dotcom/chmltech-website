from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 0.1  # Total ionic fraction (1)
B2 = 1  # Ion around water τ₁ (1)
B3 = 0.2  # Nonrandomness α (1)
B4 = -0.5  # Water around ion τ₂ (1)
B5 = 1 - B1  # Water mole fraction
B6 = exp(-B3 * B2)  # Ion weight
B7 = exp(-B3 * B4)  # Water weight
B8 = B1 / 2  # Ionic strength
B9 = B1 * B6 / (B5 + B1 * B6)  # Local ionic fraction
B10 = B5 * B7 / (B8 + B5 * B7)  # Local water fraction
B11 = B2 * B9 ** 2  # First log contribution
B12 = B11 + B4 * B7 * B1 ** 2 / (2 * (B8 + B5 * B7) ** 2)  # Local log correction
B13 = 2 * 2.92 * B8 ** 1.5 / (1 + 14.9 * sqrt(B8))  # Screening correction
B14 = B5 * exp(B12 + B13)  # Water activity

print('Water mole fraction = ', format(B5, '.8g'), sep='')
print('Ion weight = ', format(B6, '.8g'), sep='')
print('Water weight = ', format(B7, '.8g'), sep='')
print('Ionic strength = ', format(B8, '.8g'), sep='')
print('Local ionic fraction = ', format(B9, '.8g'), sep='')
print('Local water fraction = ', format(B10, '.8g'), sep='')
print('First log contribution = ', format(B11, '.8g'), sep='')
print('Local log correction = ', format(B12, '.8g'), sep='')
print('Screening correction = ', format(B13, '.8g'), sep='')
print('Water activity = ', format(B14, '.8g'), sep='')

def response(B1):
    B5 = 1 - B1
    B6 = exp(-B3 * B2)
    B7 = exp(-B3 * B4)
    B8 = B1 / 2
    B9 = B1 * B6 / (B5 + B1 * B6)
    B10 = B5 * B7 / (B8 + B5 * B7)
    B11 = B2 * B9 ** 2
    B12 = B11 + B4 * B7 * B1 ** 2 / (2 * (B8 + B5 * B7) ** 2)
    B13 = 2 * 2.92 * B8 ** 1.5 / (1 + 14.9 * sqrt(B8))
    B14 = B5 * exp(B12 + B13)
    return B14
xs = [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.055, 0.06, 0.065, 0.07, 0.075, 0.08, 0.085, 0.09, 0.095, 0.1, 0.105, 0.11, 0.115, 0.12, 0.125, 0.13, 0.135, 0.14, 0.145, 0.15]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Total ionic fraction (1)')
plt.ylabel('Water activity')
plt.tight_layout()
plt.show()
