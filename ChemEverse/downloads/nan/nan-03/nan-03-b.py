from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 2.2  # Supersaturation (dimensionless)
B6 = 0.045  # Interfacial free energy (J/m²)
B7 = 32  # Molar volume (cm³/mol)
B8 = 320  # Temperature (K)
B11 = 8.314 * B8 * log(B5) / (B7 * 1e-06)  # Positive bulk driving force (J/m³)
B12 = 2 * B6 / B11 * 1000000000.0  # Critical embryo radius (nm)
B13 = 16 * pi * B6 ** 3 / (3 * B11 ** 2)  # Barrier (J)
B14 = B13 / (1.380649e-23 * B8)  # Barrier (dimensionless)
B15 = -B14 / log(10)  # Log normalized rate (dimensionless)

print('Positive bulk driving force (J/m³) = ', format(B11, '.8g'), sep='')
print('Critical embryo radius (nm) = ', format(B12, '.8g'), sep='')
print('Barrier (J) = ', format(B13, '.8g'), sep='')
print('Barrier (dimensionless) = ', format(B14, '.8g'), sep='')
print('Log normalized rate (dimensionless) = ', format(B15, '.8g'), sep='')
