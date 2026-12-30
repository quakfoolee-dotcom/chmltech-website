from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 0.6  # Calibration removal fraction (dimensionless)
B6 = 4  # Independent observation time (h)
B7 = 0.65  # Measured removal fraction (dimensionless)
B8 = 0.025  # Assay standard deviation (dimensionless)
B11 = -log(1 - B5) / 2  # Apparent removal coefficient (h⁻¹)
B12 = 1 - exp(-B11 * B6)  # Predicted removed fraction (dimensionless)
B13 = B6 / 2 * (1 - B5) ** (B6 / 2 - 1)  # Calibration sensitivity (dimensionless)
B14 = sqrt(B8 ** 2 + (B13 * B8) ** 2)  # Discrepancy standard deviation (dimensionless)
B15 = abs(B7 - B12) / B14  # Absolute standardized discrepancy (dimensionless)

print('Apparent removal coefficient (h⁻¹) = ', format(B11, '.8g'), sep='')
print('Predicted removed fraction (dimensionless) = ', format(B12, '.8g'), sep='')
print('Calibration sensitivity (dimensionless) = ', format(B13, '.8g'), sep='')
print('Discrepancy standard deviation (dimensionless) = ', format(B14, '.8g'), sep='')
print('Absolute standardized discrepancy (dimensionless) = ', format(B15, '.8g'), sep='')
