from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.5  # Dissipation (W/kg)
B2 = 30.0  # Interfacial tension (mN/m)
B3 = 0.5  # Size ratio (–)
B4 = 10.0  # Dispersed volume (%)
B5 = B2 / 1000  # SI tension (N/m)
B6 = (B5 / 1000) ** 0.6  # Capillary factor (m^1.8/s^1.2)
B7 = 1000 * 0.725 * B6 * B1 ** (-0.4)  # Breakup scale (mm)
B8 = B3 * B7  # Sauter diameter (mm)
B9 = B4 / 100  # Dispersed fraction (–)
B10 = 6000 * B9 / B8  # Area per mixture (m²/m³)

print('SI tension (N/m) = ', format(B5, ".8g"), sep="")
print('Capillary factor (m^1.8/s^1.2) = ', format(B6, ".8g"), sep="")
print('Breakup scale (mm) = ', format(B7, ".8g"), sep="")
print('Sauter diameter (mm) = ', format(B8, ".8g"), sep="")
print('Dispersed fraction (–) = ', format(B9, ".8g"), sep="")
print('Area per mixture (m²/m³) = ', format(B10, ".8g"), sep="")
