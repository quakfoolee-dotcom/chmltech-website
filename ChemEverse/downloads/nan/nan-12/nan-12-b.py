from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 10  # Dry solid mass (kg)
B6 = 0.6  # Initial moisture, wet basis (dimensionless)
B7 = 0.05  # Final moisture, wet basis (dimensionless)
B8 = 0.65  # Apparent latent energy fraction (dimensionless)
B11 = B5 * B6 / (1 - B6)  # Initial water (kg)
B12 = B5 * B7 / (1 - B7)  # Final water (kg)
B13 = B11 - B12  # Water removed (kg)
B14 = 2.4 * B13  # Latent load (MJ)
B15 = B14 / B8  # Supplied energy (MJ)
B16 = B15 / B5  # Specific supplied energy (MJ/kg dry)

print('Initial water (kg) = ', format(B11, '.8g'), sep='')
print('Final water (kg) = ', format(B12, '.8g'), sep='')
print('Water removed (kg) = ', format(B13, '.8g'), sep='')
print('Latent load (MJ) = ', format(B14, '.8g'), sep='')
print('Supplied energy (MJ) = ', format(B15, '.8g'), sep='')
print('Specific supplied energy (MJ/kg dry) = ', format(B16, '.8g'), sep='')
