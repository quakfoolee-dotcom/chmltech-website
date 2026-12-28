from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20  # Rate (L/min)
B2 = 200  # Pressure limit (kPa)
B3 = 2  # Area (m²)
B4 = 1  # Specific resistance (10¹¹ m/kg)
B5 = 50  # Deposition (kg/m³)
B6 = B1 / 60000  # Flow (m³/s)
B7 = B6 / B3  # Flux (m/s)
B8 = B2 / (100000 * B7)  # Allowed total (10¹¹ m⁻¹)
B9 = B8 - 1  # Allowed cake (10¹¹ m⁻¹)
B10 = 1000 * B9 * B3 / (B4 * B5)  # Switch volume (L)
B11 = B10 / B1  # Time to switch (min)

print('Flow (m³/s) = ', format(B6, ".8g"), sep="")
print('Flux (m/s) = ', format(B7, ".8g"), sep="")
print('Allowed total (10¹¹ m⁻¹) = ', format(B8, ".8g"), sep="")
print('Allowed cake (10¹¹ m⁻¹) = ', format(B9, ".8g"), sep="")
print('Switch volume (L) = ', format(B10, ".8g"), sep="")
print('Time to switch (min) = ', format(B11, ".8g"), sep="")
