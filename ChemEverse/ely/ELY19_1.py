from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 2.0  # Validation volume (D)
B2 = 0.1  # Log assay SD (1)
B3 = 2.0  # Assay at D = 4 (mmol/L)
B4 = 8.0  # Initial assay (mmol/L)
B5 = 4.4  # Validation assay (mmol/L)
B6 = B1 / 4  # Weight on late assay
B7 = log(B4 / B3) / 4  # Estimated passage
B8 = B4 * exp(-B7 * B1)  # Predicted median (mmol/L)
B9 = B2 * sqrt((1 - B6) ** 2 + B6 ** 2)  # Fitted log uncertainty
B10 = sqrt(B9 ** 2 + B2 ** 2)  # New log reading uncertainty
B11 = B8 * exp(1.644853627 * B10)  # Upper 95% assay bound (mmol/L)
B12 = log(B5 / B8) / B10  # Signed validation score

print('Weight on late assay = ', format(B6, '.8g'), sep='')
print('Estimated passage = ', format(B7, '.8g'), sep='')
print('Predicted median (mmol/L) = ', format(B8, '.8g'), sep='')
print('Fitted log uncertainty = ', format(B9, '.8g'), sep='')
print('New log reading uncertainty = ', format(B10, '.8g'), sep='')
print('Upper 95% assay bound (mmol/L) = ', format(B11, '.8g'), sep='')
print('Signed validation score = ', format(B12, '.8g'), sep='')
