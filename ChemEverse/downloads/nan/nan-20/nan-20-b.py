from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 2.5  # Wash ratio D (dimensionless)
B6 = 0.9  # Wash contact factor (dimensionless)
B7 = 4  # Cake water/clean solids (kg/kg)
B8 = 0.55  # Thermal efficiency (dimensionless)
B11 = 20 * 0.98  # Clean material retained (kg)
B12 = 100 * B5  # Additional wash water (kg)
B13 = exp(-B6 * B5)  # Residual dry impurity (kg)
B14 = 1000000 * B13 / (B11 + B13)  # Dry-basis impurity (ppm)
B15 = B11 * (B7 - 0.05)  # Water evaporated (kg)
B16 = 2.26 * B15 / B8  # Delivered latent-energy estimate (MJ)
B17 = min((500 - B12) / 500, (2000 - B14) / 2000, (300 - B16) / 300)  # Minimum normalized margin (dimensionless)

print('Clean material retained (kg) = ', format(B11, '.8g'), sep='')
print('Additional wash water (kg) = ', format(B12, '.8g'), sep='')
print('Residual dry impurity (kg) = ', format(B13, '.8g'), sep='')
print('Dry-basis impurity (ppm) = ', format(B14, '.8g'), sep='')
print('Water evaporated (kg) = ', format(B15, '.8g'), sep='')
print('Delivered latent-energy estimate (MJ) = ', format(B16, '.8g'), sep='')
print('Minimum normalized margin (dimensionless) = ', format(B17, '.8g'), sep='')
