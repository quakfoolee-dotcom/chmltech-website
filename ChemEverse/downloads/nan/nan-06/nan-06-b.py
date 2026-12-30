from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 460  # Synthetic state temperature (K)
B6 = 18  # Initial formula-unit concentration (mM)
B7 = 18  # Apparent dissolution enthalpy (kJ/mol)
B8 = 30  # Model elapsed time (min)
B11 = 5 * exp(B7 * 1000 / 8.314 * (1 / 420 - 1 / B5))  # Conditional solubility (mM)
B12 = B6 / B11  # Saturation ratio (dimensionless)
B13 = max(0, B6 - B11)  # Equilibrium production potential (mM)
B14 = B13 * (1 - exp(-0.05 * B8))  # Finite-time solid-equivalent inventory (mM)
B15 = B6 - B14  # Remaining dissolved concentration (mM)
B16 = 100 * B14 / B6  # Model recovery (%)

print('Conditional solubility (mM) = ', format(B11, '.8g'), sep='')
print('Saturation ratio (dimensionless) = ', format(B12, '.8g'), sep='')
print('Equilibrium production potential (mM) = ', format(B13, '.8g'), sep='')
print('Finite-time solid-equivalent inventory (mM) = ', format(B14, '.8g'), sep='')
print('Remaining dissolved concentration (mM) = ', format(B15, '.8g'), sep='')
print('Model recovery (%) = ', format(B16, '.8g'), sep='')
