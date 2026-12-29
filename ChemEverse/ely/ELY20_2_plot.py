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

def response(B1):
    B5 = (B3 - B2) / (B4 - B2)
    B6 = -log(B5) / 2
    B7 = 12 * exp(-0.9 * B1)
    B8 = B2 + (B4 - B2) * exp(-B6 * B1)
    B9 = B7 + B8
    B10 = 100 * B7 + 50 * B8
    B11 = B1 / 2 * B5 ** (B1 / 2 - 1)
    B12 = B8 + 1.644853627 * 0.01 * sqrt(1 + B11 ** 2)
    return B12
xs = [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Wash volume (D)')
plt.ylabel('Upper B assay bound (mmol/L)')
plt.tight_layout()
plt.show()
