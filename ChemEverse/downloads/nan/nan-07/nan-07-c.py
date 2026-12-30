from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 8  # Initial mixed ion A concentration (mM)
B6 = 12  # Initial mixed ion B concentration (mM)
B7 = 1  # Conditional product (mM²)
B8 = 150  # Synthetic mixing time (ms)
B11 = B5 * B6  # Initial concentration product (mM²)
B12 = B11 / B7  # Concentration quotient ratio (dimensionless)
B13 = max(0, (B5 + B6 - sqrt((B5 - B6) ** 2 + 4 * B7)) / 2)  # Solid formula-unit concentration (mM)
B14 = B5 - B13  # Residual A (mM)
B15 = B6 - B13  # Residual B (mM)
B16 = 100 * B13 / B5  # A recovery (%)
B17 = B8 / 50  # Mixing-to-induction time (dimensionless)

print('Initial concentration product (mM²) = ', format(B11, '.8g'), sep='')
print('Concentration quotient ratio (dimensionless) = ', format(B12, '.8g'), sep='')
print('Solid formula-unit concentration (mM) = ', format(B13, '.8g'), sep='')
print('Residual A (mM) = ', format(B14, '.8g'), sep='')
print('Residual B (mM) = ', format(B15, '.8g'), sep='')
print('A recovery (%) = ', format(B16, '.8g'), sep='')
print('Mixing-to-induction time (dimensionless) = ', format(B17, '.8g'), sep='')
