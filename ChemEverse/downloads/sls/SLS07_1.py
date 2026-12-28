from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 600  # Target (L)
B2 = 200  # Pressure (kPa)
B3 = 2  # Area (m²)
B4 = 1  # Specific resistance (10¹¹ m/kg)
B5 = B1 / 1000  # Volume (m³)
B6 = 50 * B5  # Solids (kg)
B7 = B4 * B6 / B3  # Final cake (10¹¹ m⁻¹)
B8 = 1 + B7 / 2  # Mean resistance (10¹¹ m⁻¹)
B9 = 100000 * B8 * B5 / (60 * B2 * B3)  # Run time (min)
B10 = B9 + 8  # Cycle (min)

print('Volume (m³) = ', format(B5, ".8g"), sep="")
print('Solids (kg) = ', format(B6, ".8g"), sep="")
print('Final cake (10¹¹ m⁻¹) = ', format(B7, ".8g"), sep="")
print('Mean resistance (10¹¹ m⁻¹) = ', format(B8, ".8g"), sep="")
print('Run time (min) = ', format(B9, ".8g"), sep="")
print('Cycle (min) = ', format(B10, ".8g"), sep="")
