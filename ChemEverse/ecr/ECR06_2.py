from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 40  # Potential gradient (V/m)
B2 = 1  # Velocity (µm/s)
B3 = 10  # Concentration (mol/m³)
B4 = -5000  # Concentration gradient (mol/m⁴)
B5 = 1.2  # Diffusivity (10⁻⁹ m²/s)
B6 = -B5 * B4 / 1000  # Diffusive flux (µmol/(m² s))
B7 = -B5 * B3 * B1 * 96485 / (1000 * 8.314 * 300)  # Migrational flux (µmol/(m² s))
B8 = B3 * B2  # Advective flux (µmol/(m² s))
B9 = B6 + B7 + B8  # Tracer flux (µmol/(m² s))
B10 = 96485 * B9 / 1000000  # Tracer current density (A/m²)

print('Diffusive flux (µmol/(m² s)) = ', format(B6, '.8g'), sep='')
print('Migrational flux (µmol/(m² s)) = ', format(B7, '.8g'), sep='')
print('Advective flux (µmol/(m² s)) = ', format(B8, '.8g'), sep='')
print('Tracer flux (µmol/(m² s)) = ', format(B9, '.8g'), sep='')
print('Tracer current density (A/m²) = ', format(B10, '.8g'), sep='')
