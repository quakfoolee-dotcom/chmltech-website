from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.35  # Rotor diameter (m)
B2 = 150.0  # Particle diameter (µm)
B3 = 6.0  # Solids per 100 kg liquid (kg)
B4 = 5.0  # Geometry constant (–)
B5 = B2 / 1000000  # Particle size (m)
B6 = B5 ** 0.2  # Size factor (m⁰·²)
B7 = B3 ** 0.13  # Loading factor (–)
B8 = B1 ** (-0.85)  # Rotor factor (m⁻⁰·⁸⁵)
B9 = B4 * 1e-06 ** 0.1 * (9.81 * 1.5) ** 0.45 * B6 * B7 * B8  # Just-suspended frequency (1/s)
B10 = 60 * B9  # Just-suspended speed (rpm)

print('Particle size (m) = ', format(B5, ".8g"), sep="")
print('Size factor (m⁰·²) = ', format(B6, ".8g"), sep="")
print('Loading factor (–) = ', format(B7, ".8g"), sep="")
print('Rotor factor (m⁻⁰·⁸⁵) = ', format(B8, ".8g"), sep="")
print('Just-suspended frequency (1/s) = ', format(B9, ".8g"), sep="")
print('Just-suspended speed (rpm) = ', format(B10, ".8g"), sep="")
