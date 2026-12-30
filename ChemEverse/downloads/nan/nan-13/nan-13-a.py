from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 20  # AFM apex radius (nm)
B6 = 4  # Ideal ridge height (nm)
B7 = 50  # True ridge width (nm)
B8 = 1  # Sample pitch (nm)
B11 = sqrt(2 * B5 * B6 - B6 ** 2)  # Extension per side (nm)
B12 = 2 * B11  # Total broadening (nm)
B13 = B7 + B12  # Apparent footprint width (nm)
B14 = 100 * B12 / B7  # Width bias (%)
B15 = B13 / B8  # Width (intervals)

print('Extension per side (nm) = ', format(B11, '.8g'), sep='')
print('Total broadening (nm) = ', format(B12, '.8g'), sep='')
print('Apparent footprint width (nm) = ', format(B13, '.8g'), sep='')
print('Width bias (%) = ', format(B14, '.8g'), sep='')
print('Width (intervals) = ', format(B15, '.8g'), sep='')
