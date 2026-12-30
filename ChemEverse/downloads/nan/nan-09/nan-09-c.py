from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 5  # Total ligand concentration (mmol/L)
B6 = 12  # Accessible site capacity (mmol/L)
B7 = 0.8  # Affinity K (L/mmol)
B8 = 10  # Liquid volume (L)
B11 = 1 + B7 * (B6 - B5)  # Quadratic coefficient b (dimensionless)
B12 = 2 * B5 / (B11 + sqrt(B11 ** 2 + 4 * B7 * B5))  # Equilibrium free ligand (mmol/L)
B13 = B7 * B12 / (1 + B7 * B12)  # Occupied fraction (dimensionless)
B14 = B6 * B13  # Bound concentration (mmol/L)
B15 = B8 * B14  # Adsorbed amount (mmol)
B16 = 100 * B14 / B5  # Ligand utilization (%)

print('Quadratic coefficient b (dimensionless) = ', format(B11, '.8g'), sep='')
print('Equilibrium free ligand (mmol/L) = ', format(B12, '.8g'), sep='')
print('Occupied fraction (dimensionless) = ', format(B13, '.8g'), sep='')
print('Bound concentration (mmol/L) = ', format(B14, '.8g'), sep='')
print('Adsorbed amount (mmol) = ', format(B15, '.8g'), sep='')
print('Ligand utilization (%) = ', format(B16, '.8g'), sep='')
