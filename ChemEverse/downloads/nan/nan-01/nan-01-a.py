from math import exp, log, log10, sqrt, pi

# B numbers match the workbook. Use the units shown.
B5 = 50  # Particle diameter (nm)
B6 = 2.5  # Solid density (g/cm³)
B7 = 1  # Surface shell thickness (nm)
B8 = 0.75  # External area accessible (dimensionless)
B11 = B6 * pi / 6 * (B5 * 1e-07) ** 3  # Single-particle mass (g)
B12 = 1 / B11  # Particles per gram (g⁻¹)
B13 = 6000 / (B6 * B5)  # Ideal external area (m²/g)
B14 = B8 * B13  # Accessible area (m²/g)
B15 = 100 * (1 - (1 - 2 * B7 / B5) ** 3)  # Shell material (%)

print('Single-particle mass (g) = ', format(B11, '.8g'), sep='')
print('Particles per gram (g⁻¹) = ', format(B12, '.8g'), sep='')
print('Ideal external area (m²/g) = ', format(B13, '.8g'), sep='')
print('Accessible area (m²/g) = ', format(B14, '.8g'), sep='')
print('Shell material (%) = ', format(B15, '.8g'), sep='')
