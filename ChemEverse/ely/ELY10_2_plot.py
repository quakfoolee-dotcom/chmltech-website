from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 1.4  # Validation bath (mol/kg)
B2 = 0.11  # Upper log response (1)
B3 = 1  # Centre weight (1)
B4 = 0.01  # Known log SD (1)
B5 = 2 + B3  # Total weight
B6 = (0.03 + 0.08 * B3 + B2) / B5  # Fitted centre
B7 = (B2 - 0.03) / 0.8  # Interaction slope (kg/mol)
B8 = B1 - 0.5  # Validation displacement (mol/kg)
B9 = B6 + B7 * B8  # Predicted log response
B10 = 0.02 + 0.1 * B1 + 0.08 * (B1 - 0.1) * (B1 - 0.9)  # Challenge response
B11 = B4 * sqrt(1 / B5 + B8 ** 2 / 0.32)  # Mean uncertainty
B12 = sqrt(B4 ** 2 + B11 ** 2)  # Prediction uncertainty
B13 = B10 - B9  # Signed residual
B14 = B13 / B12  # Validation score

print('Total weight = ', format(B5, '.8g'), sep='')
print('Fitted centre = ', format(B6, '.8g'), sep='')
print('Interaction slope (kg/mol) = ', format(B7, '.8g'), sep='')
print('Validation displacement (mol/kg) = ', format(B8, '.8g'), sep='')
print('Predicted log response = ', format(B9, '.8g'), sep='')
print('Challenge response = ', format(B10, '.8g'), sep='')
print('Mean uncertainty = ', format(B11, '.8g'), sep='')
print('Prediction uncertainty = ', format(B12, '.8g'), sep='')
print('Signed residual = ', format(B13, '.8g'), sep='')
print('Validation score = ', format(B14, '.8g'), sep='')

def response(B1):
    B5 = 2 + B3
    B6 = (0.03 + 0.08 * B3 + B2) / B5
    B7 = (B2 - 0.03) / 0.8
    B8 = B1 - 0.5
    B9 = B6 + B7 * B8
    B10 = 0.02 + 0.1 * B1 + 0.08 * (B1 - 0.1) * (B1 - 0.9)
    B11 = B4 * sqrt(1 / B5 + B8 ** 2 / 0.32)
    B12 = sqrt(B4 ** 2 + B11 ** 2)
    B13 = B10 - B9
    B14 = B13 / B12
    return B14
xs = [0.1, 0.12, 0.14, 0.16, 0.18, 0.2, 0.22, 0.24, 0.26, 0.28, 0.3, 0.32, 0.34, 0.36, 0.38, 0.4, 0.42, 0.44, 0.46, 0.48, 0.5, 0.52, 0.54, 0.56, 0.58, 0.6, 0.62, 0.64, 0.66, 0.68, 0.7, 0.72, 0.74, 0.76, 0.78, 0.8, 0.82, 0.84, 0.86, 0.88, 0.9, 0.92, 0.94, 0.96, 0.98, 1.0, 1.02, 1.04, 1.06, 1.08, 1.1, 1.12, 1.14, 1.16, 1.18, 1.2, 1.22, 1.24, 1.26, 1.28, 1.3, 1.32, 1.34, 1.36, 1.38, 1.4, 1.42, 1.44, 1.46, 1.48, 1.5]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Validation bath (mol/kg)')
plt.ylabel('Validation score')
plt.tight_layout()
plt.show()
