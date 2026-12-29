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
