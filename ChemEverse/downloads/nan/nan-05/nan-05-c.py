from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 2.5  # Effective functionality (dimensionless)
B6 = 0.15  # Conversion constant (min⁻¹)
B7 = 18  # Elapsed time (min)
B10 = 100 * (1 - exp(-B6 * B7))  # Site conversion (%)
B11 = 100 / (B5 - 1)  # Ideal critical conversion (%)
B12 = (B5 - 1) * B10 / 100  # Branching factor (dimensionless)
B13 = -log(1 - B11 / 100) / B6  # Ideal gel threshold time (min)
B14 = B12 - 1  # Connectivity margin (dimensionless)

print('Site conversion (%) = ', format(B10, '.8g'), sep='')
print('Ideal critical conversion (%) = ', format(B11, '.8g'), sep='')
print('Branching factor (dimensionless) = ', format(B12, '.8g'), sep='')
print('Ideal gel threshold time (min) = ', format(B13, '.8g'), sep='')
print('Connectivity margin (dimensionless) = ', format(B14, '.8g'), sep='')
