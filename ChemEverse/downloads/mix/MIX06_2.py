from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 380.0  # Liquid power (W)
B2 = 15.5  # Local multiplier (–)
B3 = 0.46  # Liquid volume (m³)
B4 = 1.75  # Kinematic viscosity (mm²/s)
B5 = B1 / (1000 * B3)  # Mean dissipation (W/kg)
B6 = B2 * B5  # Local dissipation (W/kg)
B7 = B4 / 1000000  # SI viscosity (m²/s)
B8 = 1000 * sqrt(B7 / B6)  # Kolmogorov time (ms)
B9 = (B7 * B6) ** 0.25  # Velocity scale (m/s)
B10 = 1000000 * (B7 ** 3 / B6) ** 0.25  # Kolmogorov length (µm)

print('Mean dissipation (W/kg) = ', format(B5, ".8g"), sep="")
print('Local dissipation (W/kg) = ', format(B6, ".8g"), sep="")
print('SI viscosity (m²/s) = ', format(B7, ".8g"), sep="")
print('Kolmogorov time (ms) = ', format(B8, ".8g"), sep="")
print('Velocity scale (m/s) = ', format(B9, ".8g"), sep="")
print('Kolmogorov length (µm) = ', format(B10, ".8g"), sep="")
