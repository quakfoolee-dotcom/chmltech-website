from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 10  # Particle radius (nm)
B6 = 0.1  # Interfacial free energy (J/m²)
B7 = 25  # Molar volume (cm³/mol)
B8 = 300  # Temperature (K)
B11 = 2 * B6 * B7 * 1000 / B5  # Capillarity energy scale (J/mol)
B12 = B11 / (8.314 * B8)  # Curvature exponent (dimensionless)
B13 = exp(B12)  # Curved to bulk solubility (dimensionless)
B14 = 2 * B6 * 1000 / B5  # Capillary stress scale (MPa)

print('Capillarity energy scale (J/mol) = ', format(B11, '.8g'), sep='')
print('Curvature exponent (dimensionless) = ', format(B12, '.8g'), sep='')
print('Curved to bulk solubility (dimensionless) = ', format(B13, '.8g'), sep='')
print('Capillary stress scale (MPa) = ', format(B14, '.8g'), sep='')
