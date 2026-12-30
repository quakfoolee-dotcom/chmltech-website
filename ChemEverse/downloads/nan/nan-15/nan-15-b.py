from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 0.034  # BET slope (g/(std cm³))
B6 = 0.006  # BET intercept (g/(std cm³))
B7 = 0.7  # Accessible pore volume (cm³/g)
B10 = 1 / (B5 + B6)  # Monolayer uptake (std cm³/g)
B11 = 1 + B5 / B6  # BET constant (dimensionless)
B12 = B10 * 6.02214076e+23 * 1.62e-19 / 22414  # Specific area (m²/g)
B13 = 4000 * B7 / B12  # Equivalent cylindrical diameter (nm)

print('Monolayer uptake (std cm³/g) = ', format(B10, '.8g'), sep='')
print('BET constant (dimensionless) = ', format(B11, '.8g'), sep='')
print('Specific area (m²/g) = ', format(B12, '.8g'), sep='')
print('Equivalent cylindrical diameter (nm) = ', format(B13, '.8g'), sep='')
