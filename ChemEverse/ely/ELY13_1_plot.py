from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 2.0  # A total (mmol/L)
B2 = 1.0  # B total (mmol/L)
B3 = 7.0  # Solubility pKsp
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

def response(B1):
    B5 = 10 ** (6 - B3) / B4 ** 2
    B6 = log10(B1 * B2 / B5)
    B7 = sqrt((B1 - B2) ** 2 + 4 * B5)
    B8 = max(0, 2 * (B1 * B2 - B5) / (B1 + B2 + B7))
    B9 = B2 - B8
    B10 = B1 - B8
    B11 = B10 * B9 / B5
    B12 = 100 * B8 / B1
    return B12
xs = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('A total (mmol/L)')
plt.ylabel('A precipitated (%)')
plt.tight_layout()
plt.show()
