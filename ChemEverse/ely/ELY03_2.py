from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 10  # NaCl (mmol/kg water)
B2 = 3  # CaCl₂ (mmol/kg water)
B3 = 3  # Water mass (kg)
B4 = 14  # Chloride assay (mmol/kg)
B5 = B1 + 2 * B2  # Positive equivalents (mmol charge/kg)
B6 = B5  # Predicted chloride (mmol/kg)
B7 = B6 - B4  # Chloride residual (mmol/kg)
B8 = (B1 + 4 * B2) / 2  # Cation contribution (mmol/kg)
B9 = B6 / 2  # Anion contribution (mmol/kg)
B10 = B8 + B9  # Model ionic strength (mmol/kg)
B11 = B7 * B3  # Inventory discrepancy (mmol charge)

print('Positive equivalents (mmol charge/kg) = ', format(B5, '.8g'), sep='')
print('Predicted chloride (mmol/kg) = ', format(B6, '.8g'), sep='')
print('Chloride residual (mmol/kg) = ', format(B7, '.8g'), sep='')
print('Cation contribution (mmol/kg) = ', format(B8, '.8g'), sep='')
print('Anion contribution (mmol/kg) = ', format(B9, '.8g'), sep='')
print('Model ionic strength (mmol/kg) = ', format(B10, '.8g'), sep='')
print('Inventory discrepancy (mmol charge) = ', format(B11, '.8g'), sep='')
