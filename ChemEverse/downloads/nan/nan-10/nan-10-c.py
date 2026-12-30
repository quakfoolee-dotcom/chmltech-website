from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 3  # Initial number (10¹⁵ m⁻³)
B6 = 4.5  # Liquid viscosity (mPa·s)
B7 = 0.2  # Sticking efficiency (dimensionless)
B8 = 600  # Hold time (s)
B11 = 8 * 1.380649e-23 * 298 / (3 * B6 / 1000)  # Encounter kernel (m³/s)
B12 = B7 * B11 * B5 * 1000000000000000.0 * B8 / 2  # Aggregation exposure (dimensionless)
B13 = 1 / (1 + B12)  # Remaining number fraction (dimensionless)
B14 = B5 * B13  # Object concentration (10¹⁵ m⁻³)
B15 = (1 / B13) ** (1 / 3)  # Volume-equivalent size ratio (dimensionless)

print('Encounter kernel (m³/s) = ', format(B11, '.8g'), sep='')
print('Aggregation exposure (dimensionless) = ', format(B12, '.8g'), sep='')
print('Remaining number fraction (dimensionless) = ', format(B13, '.8g'), sep='')
print('Object concentration (10¹⁵ m⁻³) = ', format(B14, '.8g'), sep='')
print('Volume-equivalent size ratio (dimensionless) = ', format(B15, '.8g'), sep='')
