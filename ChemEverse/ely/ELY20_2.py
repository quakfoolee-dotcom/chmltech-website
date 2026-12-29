from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 5.0  # Wash volume (D)
B2 = 0.04  # Assigned B floor (mmol/L)
B3 = 0.79  # Assay at D = 2 (mmol/L)
B4 = 2.0  # Initial B (mmol/L)
B5 = (B3 - B2) / (B4 - B2)  # Removable fraction after two volumes
B6 = -log(B5) / 2  # Conditional B passage
B7 = 12 * exp(-0.9 * B1)  # Dissolved AX (mmol/L)
B8 = B2 + (B4 - B2) * exp(-B6 * B1)  # Dissolved BX (mmol/L)
B9 = B7 + B8  # Expected X (mmol/L)
B10 = 100 * B7 + 50 * B8  # Predicted conductivity (µS/cm)
B11 = B1 / 2 * B5 ** (B1 / 2 - 1)  # Late assay sensitivity
B12 = B8 + 1.644853627 * 0.01 * sqrt(1 + B11 ** 2)  # Upper B assay bound (mmol/L)

print('Removable fraction after two volumes = ', format(B5, '.8g'), sep='')
print('Conditional B passage = ', format(B6, '.8g'), sep='')
print('Dissolved AX (mmol/L) = ', format(B7, '.8g'), sep='')
print('Dissolved BX (mmol/L) = ', format(B8, '.8g'), sep='')
print('Expected X (mmol/L) = ', format(B9, '.8g'), sep='')
print('Predicted conductivity (µS/cm) = ', format(B10, '.8g'), sep='')
print('Late assay sensitivity = ', format(B11, '.8g'), sep='')
print('Upper B assay bound (mmol/L) = ', format(B12, '.8g'), sep='')
