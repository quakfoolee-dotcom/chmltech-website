from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 0.1  # Salt molality (mmol/kg)
B2 = 78.4  # Relative permittivity (1)
B3 = 298  # Temperature (K)
B4 = 997  # Solvent density (kg/m³)
B5 = B1 * B4 / 1000  # Salt concentration (mol/m³)
B6 = 16710.09469 / (B2 * B3)  # Bjerrum length (nm)
B7 = 0.000602214076 * B5  # Each ion density (nm⁻³)
B8 = 8 * 3.141592653589793 * B6 * B7  # Squared screening parameter (nm⁻²)
B9 = 1 / sqrt(B8)  # Debye length (nm)
B10 = -B6 / (2 * B9)  # Log mean coefficient
B11 = exp(B10)  # Mean coefficient

print('Salt concentration (mol/m³) = ', format(B5, '.8g'), sep='')
print('Bjerrum length (nm) = ', format(B6, '.8g'), sep='')
print('Each ion density (nm⁻³) = ', format(B7, '.8g'), sep='')
print('Squared screening parameter (nm⁻²) = ', format(B8, '.8g'), sep='')
print('Debye length (nm) = ', format(B9, '.8g'), sep='')
print('Log mean coefficient = ', format(B10, '.8g'), sep='')
print('Mean coefficient = ', format(B11, '.8g'), sep='')
