from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = -10.0  # Standard reaction energy (kJ/mol)
B2 = 0.9  # Mean ionic coefficient
B3 = 320.0  # Temperature (K)
B4 = 20.0  # Each initial total (mmol/L)
B5 = 0.008314462618 * B3  # Thermal energy scale (kJ/mol)
B6 = 2 * B5 * log(B2)  # Medium shift (kJ/mol)
B7 = exp(-(B1 + B6) / (2 * B5))  # Equilibrium ratio
B8 = B7 / (1 + B7)  # Optimal fraction
B9 = B4 * B8  # Extent concentration (mmol/L)
B10 = -2 * B5 * log(1 + B7)  # Minimum finite Gibbs change (kJ/mol)
B11 = 2 * B5 / (B8 * (1 - B8))  # Local curvature (kJ/mol)
B12 = 100 * B8  # Equilibrium conversion (%)

print('Thermal energy scale (kJ/mol) = ', format(B5, '.8g'), sep='')
print('Medium shift (kJ/mol) = ', format(B6, '.8g'), sep='')
print('Equilibrium ratio = ', format(B7, '.8g'), sep='')
print('Optimal fraction = ', format(B8, '.8g'), sep='')
print('Extent concentration (mmol/L) = ', format(B9, '.8g'), sep='')
print('Minimum finite Gibbs change (kJ/mol) = ', format(B10, '.8g'), sep='')
print('Local curvature (kJ/mol) = ', format(B11, '.8g'), sep='')
print('Equilibrium conversion (%) = ', format(B12, '.8g'), sep='')
