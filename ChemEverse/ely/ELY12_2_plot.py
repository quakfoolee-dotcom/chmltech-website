from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 1.0  # Ligand total (mmol/L)
B2 = 2.0  # Metal total (mmol/L)
B3 = 5.0  # Log₁₀ binding coefficient (L/mol basis)
B4 = -2.0  # Buffered pH minus pKa
B5 = 1 / (1 + 10 ** (-B4))  # Active fraction
B6 = B5 * 10 ** (B3 - 3)  # Conditional affinity (L/mmol)
B7 = 1 + B6 * (B1 + B2)  # Linear coefficient magnitude
B8 = sqrt(1 + 2 * B6 * (B1 + B2) + B6 ** 2 * (B1 - B2) ** 2)  # Discriminant root
B9 = 2 * B6 * B1 * B2 / (B7 + B8)  # Complex concentration (mmol/L)
B10 = B2 - B9  # Free metal (mmol/L)
B11 = B5 * (B1 - B9)  # Free active ligand (mmol/L)
B12 = 100 * B9 / B2  # Metal bound (%)

print('Active fraction = ', format(B5, '.8g'), sep='')
print('Conditional affinity (L/mmol) = ', format(B6, '.8g'), sep='')
print('Linear coefficient magnitude = ', format(B7, '.8g'), sep='')
print('Discriminant root = ', format(B8, '.8g'), sep='')
print('Complex concentration (mmol/L) = ', format(B9, '.8g'), sep='')
print('Free metal (mmol/L) = ', format(B10, '.8g'), sep='')
print('Free active ligand (mmol/L) = ', format(B11, '.8g'), sep='')
print('Metal bound (%) = ', format(B12, '.8g'), sep='')

def response(B1):
    B5 = 1 / (1 + 10 ** (-B4))
    B6 = B5 * 10 ** (B3 - 3)
    B7 = 1 + B6 * (B1 + B2)
    B8 = sqrt(1 + 2 * B6 * (B1 + B2) + B6 ** 2 * (B1 - B2) ** 2)
    B9 = 2 * B6 * B1 * B2 / (B7 + B8)
    B10 = B2 - B9
    B11 = B5 * (B1 - B9)
    B12 = 100 * B9 / B2
    return B12
xs = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Ligand total (mmol/L)')
plt.ylabel('Metal bound (%)')
plt.tight_layout()
plt.show()
