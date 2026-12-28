from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.75  # Vessel diameter ratio (–)
B2 = 15.5  # Pilot gas rate (m³/h)
B3 = 0.66  # Pilot tank diameter (m)
B4 = 1.35  # Power density (kW/m³)
B5 = B2 * B1 ** 3  # Gas rate (m³/h)
B6 = pi / 4 * (B3 * B1) ** 2  # Tank cross section (m²)
B7 = B5 / (3600 * B6)  # Superficial velocity (m/s)
B8 = 40 * B4 ** 0.4 * (B7 / 0.01) ** 0.5  # Transfer coefficient (1/h)
B9 = B6 * B3 * B1  # Working volume (m³)
B10 = B8 * B9 * 0.004  # Transfer capacity (kg/h)

print('Gas rate (m³/h) = ', format(B5, ".8g"), sep="")
print('Tank cross section (m²) = ', format(B6, ".8g"), sep="")
print('Superficial velocity (m/s) = ', format(B7, ".8g"), sep="")
print('Transfer coefficient (1/h) = ', format(B8, ".8g"), sep="")
print('Working volume (m³) = ', format(B9, ".8g"), sep="")
print('Transfer capacity (kg/h) = ', format(B10, ".8g"), sep="")
