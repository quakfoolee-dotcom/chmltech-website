from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 1.2  # Working volume (m³)
B6 = 20  # Feed flow (L/min)
B7 = 2  # Apparent rate coefficient (h⁻¹)
B10 = B6 * 0.06  # Feed flow (m³/h)
B11 = B5 / B10  # Mean residence (h)
B12 = B7 * B11  # Damköhler number (dimensionless)
B13 = 100 * B12 / (1 + B12)  # Mixed conversion (%)
B14 = 100 * (1 - exp(-B12))  # Plug-flow conversion (%)
B15 = 10 * B10 * B13 / 100  # Converted equivalent (kg/h)

print('Feed flow (m³/h) = ', format(B10, '.8g'), sep='')
print('Mean residence (h) = ', format(B11, '.8g'), sep='')
print('Damköhler number (dimensionless) = ', format(B12, '.8g'), sep='')
print('Mixed conversion (%) = ', format(B13, '.8g'), sep='')
print('Plug-flow conversion (%) = ', format(B14, '.8g'), sep='')
print('Converted equivalent (kg/h) = ', format(B15, '.8g'), sep='')
