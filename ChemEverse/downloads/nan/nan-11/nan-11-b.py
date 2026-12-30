from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 8  # Initial impurity (g/L)
B6 = 0.45  # Observed rejection (dimensionless)
B7 = 5  # Wash (diavolumes)
B8 = 100  # Retentate liquid volume (L)
B11 = 1 - B6  # Sieving (dimensionless)
B12 = B5 * exp(-B11 * B7)  # Remaining concentration (g/L)
B13 = B8 * B12  # Remaining impurity (g)
B14 = B8 * (B5 - B12)  # Removed impurity (g)
B15 = B7 * B8  # Clean wash (L)
B16 = 100 * (1 - B12 / B5)  # Clearance (%)

print('Sieving (dimensionless) = ', format(B11, '.8g'), sep='')
print('Remaining concentration (g/L) = ', format(B12, '.8g'), sep='')
print('Remaining impurity (g) = ', format(B13, '.8g'), sep='')
print('Removed impurity (g) = ', format(B14, '.8g'), sep='')
print('Clean wash (L) = ', format(B15, '.8g'), sep='')
print('Clearance (%) = ', format(B16, '.8g'), sep='')
