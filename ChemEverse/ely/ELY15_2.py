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
