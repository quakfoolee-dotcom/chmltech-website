from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.5  # Linear scale (–)
B2 = 640.0  # Overall coefficient (W/m²/K)
B3 = 0.46  # Pilot area (m²)
B4 = 53.0  # Pilot fill (L)
B5 = B4 * B1 ** 3 / 1000  # Working volume (m³)
B6 = B3 * B1 ** 2  # Active area (m²)
B7 = B2 * B6 / 1000  # Conductance (kW/K)
B8 = 4000 * B5  # Heat capacity (kJ/K)
B9 = B8 / (60 * B7)  # Time constant (min)
B10 = B9 * log(10)  # Time to close 90% of gap (min)

print('Working volume (m³) = ', format(B5, ".8g"), sep="")
print('Active area (m²) = ', format(B6, ".8g"), sep="")
print('Conductance (kW/K) = ', format(B7, ".8g"), sep="")
print('Heat capacity (kJ/K) = ', format(B8, ".8g"), sep="")
print('Time constant (min) = ', format(B9, ".8g"), sep="")
print('Time to close 90% of gap (min) = ', format(B10, ".8g"), sep="")
