from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 200  # Thickness (µm)
B2 = 0.1  # Rate (1/s)
B3 = 1  # Diffusivity (10⁻⁹ m²/s)
B4 = 40  # Face concentration (mol/m³)
B5 = sqrt(1000 * B3 / B2)  # Penetration length (µm)
B6 = B1 / B5  # Thiele modulus
B7 = (1 - exp(-2 * B6)) / (1 + exp(-2 * B6))  # Plateau fraction
B8 = B7 / B6  # Effectiveness
B9 = 2 * B4 * exp(-B6) / (1 + exp(-2 * B6))  # Back concentration (mol/m³)
B10 = 96485 * B2 * B4 * B1 * B8 / 1000000  # Geometric current (A/m²)

print('Penetration length (µm) = ', format(B5, '.8g'), sep='')
print('Thiele modulus = ', format(B6, '.8g'), sep='')
print('Plateau fraction = ', format(B7, '.8g'), sep='')
print('Effectiveness = ', format(B8, '.8g'), sep='')
print('Back concentration (mol/m³) = ', format(B9, '.8g'), sep='')
print('Geometric current (A/m²) = ', format(B10, '.8g'), sep='')
