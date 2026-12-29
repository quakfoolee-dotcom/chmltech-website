from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 80  # Draw (% of limit)
B2 = 75  # Film thickness (µm)
B3 = 40  # Bulk oxidant (mol/m³)
B4 = 1.5  # Diffusivity (10⁻⁹ m²/s)
B5 = B4 * 0.001 / B2  # Transfer coefficient (m/s)
B6 = 96485 * B5 * B3  # Transport limit (A/m²)
B7 = B1 / 100  # Draw fraction
B8 = B7 * B6  # Target current density (A/m²)
B9 = B3 * (1 - B7)  # Surface oxidant (mol/m³)
B10 = -(8314 * 300 / 96485) * log(1 - B7)  # Concentration loss (mV)

print('Transfer coefficient (m/s) = ', format(B5, '.8g'), sep='')
print('Transport limit (A/m²) = ', format(B6, '.8g'), sep='')
print('Draw fraction = ', format(B7, '.8g'), sep='')
print('Target current density (A/m²) = ', format(B8, '.8g'), sep='')
print('Surface oxidant (mol/m³) = ', format(B9, '.8g'), sep='')
print('Concentration loss (mV) = ', format(B10, '.8g'), sep='')
