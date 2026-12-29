from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 1.0  # A total (mmol/L)
B2 = 1.0  # B total (mmol/L)
B3 = 6.0  # Solubility pKsp
B4 = 0.8  # Mean activity coefficient
B5 = 10 ** (6 - B3) / B4 ** 2  # Saturation product ((mmol/L)²)
B6 = log10(B1 * B2 / B5)  # Initial saturation index
B7 = sqrt((B1 - B2) ** 2 + 4 * B5)  # Root separation (mmol/L)
B8 = max(0, 2 * (B1 * B2 - B5) / (B1 + B2 + B7))  # Solid inventory (mmol/L)
B9 = B2 - B8  # Residual B (mmol/L)
B10 = B1 - B8  # Residual A (mmol/L)
B11 = B10 * B9 / B5  # Final saturation ratio
B12 = 100 * B8 / B1  # A precipitated (%)

print('Saturation product ((mmol/L)²) = ', format(B5, '.8g'), sep='')
print('Initial saturation index = ', format(B6, '.8g'), sep='')
print('Root separation (mmol/L) = ', format(B7, '.8g'), sep='')
print('Solid inventory (mmol/L) = ', format(B8, '.8g'), sep='')
print('Residual B (mmol/L) = ', format(B9, '.8g'), sep='')
print('Residual A (mmol/L) = ', format(B10, '.8g'), sep='')
print('Final saturation ratio = ', format(B11, '.8g'), sep='')
print('A precipitated (%) = ', format(B12, '.8g'), sep='')
