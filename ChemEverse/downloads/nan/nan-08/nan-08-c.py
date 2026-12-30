from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 10  # Dry feed carbon (kg)
B6 = 0.95  # Carbon recovery (dimensionless)
B7 = 0.08  # Atomic O:C (mol/mol)
B8 = 0.04  # Product water on a wet mass basis (dimensionless)
B11 = B5 * B6  # Recovered carbon (kg)
B12 = B11 * (16 / 12) * B7  # Oxygen mass (kg)
B13 = B11 + B12  # Dry binary product (kg)
B14 = B13 / (1 - B8)  # Wet product (kg)
B15 = 100 * B13 / B5  # Dry mass yield (%)
B16 = B5 - B11  # Carbon lost from product (kg)

print('Recovered carbon (kg) = ', format(B11, '.8g'), sep='')
print('Oxygen mass (kg) = ', format(B12, '.8g'), sep='')
print('Dry binary product (kg) = ', format(B13, '.8g'), sep='')
print('Wet product (kg) = ', format(B14, '.8g'), sep='')
print('Dry mass yield (%) = ', format(B15, '.8g'), sep='')
print('Carbon lost from product (kg) = ', format(B16, '.8g'), sep='')
