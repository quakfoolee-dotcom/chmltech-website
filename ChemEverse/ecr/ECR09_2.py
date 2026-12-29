from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 2  # Activation (mΩ m²)
B2 = 26  # Film limit (A/m²)
B3 = 5  # Near gap (mm)
B4 = 5  # Conductivity (S/m)
B5 = 2  # Drive (mV)
B6 = B3 / B4  # Near liquid resistance (mΩ m²)
B7 = (2 * B6 + B1) / (B6 + B1)  # Secondary ratio
B8 = 8314 * 300 / (96485 * B2)  # Film slope (mΩ m²)
B9 = B5 / (B6 + B1 + B8)  # Near current (A/m²)
B10 = B5 / (2 * B6 + B1 + B8)  # Far current (A/m²)
B11 = 100 * B9 / B2  # Near utilization (%)
B12 = B9 / B10  # Tertiary ratio estimate

print('Near liquid resistance (mΩ m²) = ', format(B6, '.8g'), sep='')
print('Secondary ratio = ', format(B7, '.8g'), sep='')
print('Film slope (mΩ m²) = ', format(B8, '.8g'), sep='')
print('Near current (A/m²) = ', format(B9, '.8g'), sep='')
print('Far current (A/m²) = ', format(B10, '.8g'), sep='')
print('Near utilization (%) = ', format(B11, '.8g'), sep='')
print('Tertiary ratio estimate = ', format(B12, '.8g'), sep='')
