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

def response(B1):
    B5 = B1 + 2 * B2
    B6 = B5
    B7 = B6 - B4
    B8 = (B1 + 4 * B2) / 2
    B9 = B6 / 2
    B10 = B8 + B9
    B11 = B7 * B3
    return B11
xs = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0, 10.5, 11.0, 11.5, 12.0, 12.5, 13.0, 13.5, 14.0, 14.5, 15.0, 15.5, 16.0, 16.5, 17.0, 17.5, 18.0, 18.5, 19.0, 19.5, 20.0, 20.5, 21.0, 21.5, 22.0, 22.5, 23.0, 23.5, 24.0, 24.5, 25.0, 25.5, 26.0, 26.5, 27.0, 27.5, 28.0, 28.5, 29.0, 29.5, 30.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('NaCl (mmol/kg water)')
plt.ylabel('Inventory discrepancy (mmol charge)')
plt.tight_layout()
plt.show()
