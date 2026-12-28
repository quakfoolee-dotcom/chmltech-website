from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.0  # Length ratio (–)
B2 = 10.0  # Heat load density (kW/m³)
B3 = 12.0  # Initial area density (m²/m³)
B4 = 400.0  # Overall coefficient (W/m²/K)
B5 = B1 ** 3  # Volume ratio (–)
B6 = B1 ** 2  # Area ratio (–)
B7 = B3 * B6 / B5  # Area density (m²/m³)
B8 = B7 * B4  # Conductance density (W/m³/K)
B9 = B2 / B7  # Wall heat flux (kW/m²)
B10 = 1000 * B2 / B8  # Required driving difference (K)

print('Volume ratio (–) = ', format(B5, ".8g"), sep="")
print('Area ratio (–) = ', format(B6, ".8g"), sep="")
print('Area density (m²/m³) = ', format(B7, ".8g"), sep="")
print('Conductance density (W/m³/K) = ', format(B8, ".8g"), sep="")
print('Wall heat flux (kW/m²) = ', format(B9, ".8g"), sep="")
print('Required driving difference (K) = ', format(B10, ".8g"), sep="")
