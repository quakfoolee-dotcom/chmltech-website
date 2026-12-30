from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 0.35  # Observed FWHM in 2θ (°)
B6 = 0.25  # Instrument FWHM in 2θ (°)
B7 = 0.9  # Shape factor (dimensionless)
B8 = 0.154  # X-ray wavelength (nm)
B11 = sqrt(B5 ** 2 - B6 ** 2)  # Corrected FWHM (°)
B12 = B11 * pi / 180  # Corrected FWHM (rad)
B13 = B7 * B8 / (B12 * 0.9743700648)  # Coherent domain estimate (nm)
B14 = B7 * B8 / (B5 * pi / 180 * 0.9743700648)  # Uncorrected estimate (nm)
B15 = B8 / (2 * 0.2249510543)  # Bragg spacing (nm)

print('Corrected FWHM (°) = ', format(B11, '.8g'), sep='')
print('Corrected FWHM (rad) = ', format(B12, '.8g'), sep='')
print('Coherent domain estimate (nm) = ', format(B13, '.8g'), sep='')
print('Uncorrected estimate (nm) = ', format(B14, '.8g'), sep='')
print('Bragg spacing (nm) = ', format(B15, '.8g'), sep='')
