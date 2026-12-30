from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 6  # Initial sample analyte mass (µg)
B6 = 1.6  # Follow-up analyte mass (µg)
B7 = 0.2  # Shared blank mass (µg)
B8 = 1.2  # Matched sampled air volume (m³)
B11 = (B5 - B7) / B8  # Initial corrected concentration (µg/m³)
B12 = (B6 - B7) / B8  # Follow-up corrected concentration (µg/m³)
B13 = B11 - B12  # Concentration reduction (µg/m³)
B14 = 100 * (1 - B12 / B11)  # Relative reduction (%)

print('Initial corrected concentration (µg/m³) = ', format(B11, '.8g'), sep='')
print('Follow-up corrected concentration (µg/m³) = ', format(B12, '.8g'), sep='')
print('Concentration reduction (µg/m³) = ', format(B13, '.8g'), sep='')
print('Relative reduction (%) = ', format(B14, '.8g'), sep='')
