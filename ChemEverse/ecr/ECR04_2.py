from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = -50  # Overpotential (mV)
B2 = 0.65  # Anodic coefficient
B3 = 10  # Exchange density (A/m²)
B4 = 300  # Temperature (K)
B5 = 1000 * 8.314 * B4 / 96485  # Thermal voltage (mV)
B6 = B1 / B5  # Scaled drive
B7 = B3 * exp(B2 * B6)  # Anodic magnitude (A/m²)
B8 = B3 * exp((B2 - 1) * B6)  # Cathodic magnitude (A/m²)
B9 = B7 - B8  # Net current density (A/m²)

print('Thermal voltage (mV) = ', format(B5, '.8g'), sep='')
print('Scaled drive = ', format(B6, '.8g'), sep='')
print('Anodic magnitude (A/m²) = ', format(B7, '.8g'), sep='')
print('Cathodic magnitude (A/m²) = ', format(B8, '.8g'), sep='')
print('Net current density (A/m²) = ', format(B9, '.8g'), sep='')
