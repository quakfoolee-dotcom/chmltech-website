from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 8  # Initial count (10¹⁵ m⁻³)
B6 = 1  # Effective kernel (10⁻¹⁷ m³/s)
B7 = 180  # Elapsed time (s)
B8 = 40  # Initial diameter (nm)
B11 = B6 * B5 * B7 * 0.01 / 2  # Collision clock (dimensionless)
B12 = B5 / (1 + B11)  # Remaining count (10¹⁵ m⁻³)
B13 = 100 * B12 / B5  # Count remaining (%)
B14 = B5 / B12  # Mean aggregation number (dimensionless)
B15 = B8 * B14 ** (1 / 3)  # Compact-equivalent size (nm)
B16 = B5 * 1000000000000000.0 * pi / 6 * (B8 * 1e-09) ** 3  # Solids volume fraction (dimensionless)

print('Collision clock (dimensionless) = ', format(B11, '.8g'), sep='')
print('Remaining count (10¹⁵ m⁻³) = ', format(B12, '.8g'), sep='')
print('Count remaining (%) = ', format(B13, '.8g'), sep='')
print('Mean aggregation number (dimensionless) = ', format(B14, '.8g'), sep='')
print('Compact-equivalent size (nm) = ', format(B15, '.8g'), sep='')
print('Solids volume fraction (dimensionless) = ', format(B16, '.8g'), sep='')
