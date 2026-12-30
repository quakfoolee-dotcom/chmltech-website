from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 0.1  # Filler volume fraction (dimensionless)
B6 = 50  # Particle radius (nm)
B7 = 24.5  # Boundary resistance (10⁻⁸ m²·K/W)
B8 = 10  # Intrinsic filler conductivity (W/(m·K))
B11 = B7 * 1e-08 * B8 / (B6 * 1e-09)  # Boundary-to-filler resistance ratio (dimensionless)
B12 = B8 / (1 + B11)  # Apparent filler conductivity (W/(m·K))
B13 = (B12 - 0.2) / (B12 + 0.4)  # Thermal contrast factor (dimensionless)
B14 = 0.2 * (1 + 2 * B5 * B13) / (1 - B5 * B13)  # Effective conductivity (W/(m·K))
B15 = 100 * (B14 / 0.2 - 1)  # Conductivity change (%)

print('Boundary-to-filler resistance ratio (dimensionless) = ', format(B11, '.8g'), sep='')
print('Apparent filler conductivity (W/(m·K)) = ', format(B12, '.8g'), sep='')
print('Thermal contrast factor (dimensionless) = ', format(B13, '.8g'), sep='')
print('Effective conductivity (W/(m·K)) = ', format(B14, '.8g'), sep='')
print('Conductivity change (%) = ', format(B15, '.8g'), sep='')
