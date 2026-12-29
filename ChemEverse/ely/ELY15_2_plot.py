from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 2.0  # Salt (mmol/L)
B2 = 1.0  # Cation D (10⁻⁹ m²/s)
B3 = 1.5  # Anion D (10⁻⁹ m²/s)
B4 = 0.85  # Measured to ideal ratio
B5 = 0.5  # Cell constant (cm⁻¹)
B6 = (B2 + B3) * 10 ** (-9)  # Diffusivity sum (m²/s)
B7 = B2 / (B2 + B3)  # Independent cation share
B8 = 10000 * 96485.33212 ** 2 * B1 * B6 / (8.314462618 * 298.15)  # Ideal conductivity (µS/cm)
B9 = B4 * B8  # Adjusted conductivity (µS/cm)
B10 = B9 / B5  # Cell conductance (µS)
B11 = B10 * B5 / 10000  # Recovered conductivity (S/m)
B12 = 96485.33212 ** 2 * B6 / (8.314462618 * 298.15)  # Ideal calibration slope (S·m²/mol)
B13 = B11 / B12  # Apparent salt (mmol/L)

print('Diffusivity sum (m²/s) = ', format(B6, '.8g'), sep='')
print('Independent cation share = ', format(B7, '.8g'), sep='')
print('Ideal conductivity (µS/cm) = ', format(B8, '.8g'), sep='')
print('Adjusted conductivity (µS/cm) = ', format(B9, '.8g'), sep='')
print('Cell conductance (µS) = ', format(B10, '.8g'), sep='')
print('Recovered conductivity (S/m) = ', format(B11, '.8g'), sep='')
print('Ideal calibration slope (S·m²/mol) = ', format(B12, '.8g'), sep='')
print('Apparent salt (mmol/L) = ', format(B13, '.8g'), sep='')

def response(B1):
    B6 = (B2 + B3) * 10 ** (-9)
    B7 = B2 / (B2 + B3)
    B8 = 10000 * 96485.33212 ** 2 * B1 * B6 / (8.314462618 * 298.15)
    B9 = B4 * B8
    B10 = B9 / B5
    B11 = B10 * B5 / 10000
    B12 = 96485.33212 ** 2 * B6 / (8.314462618 * 298.15)
    B13 = B11 / B12
    return B13
xs = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0, 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7, 5.8, 5.9, 6.0, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 6.8, 6.9, 7.0, 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8, 7.9, 8.0, 8.1, 8.2, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 8.9, 9.0, 9.1, 9.2, 9.3, 9.4, 9.5, 9.6, 9.7, 9.8, 9.9, 10.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Salt (mmol/L)')
plt.ylabel('Apparent salt (mmol/L)')
plt.tight_layout()
plt.show()
