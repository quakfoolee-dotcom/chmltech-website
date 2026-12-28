from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1.5  # Rise (K)
B2 = 600.0  # Capacity (J/K)
B3 = 30.0  # Interval (s)
B4 = 24.0  # Mean jacket (W)
B5 = 4.0  # Stirring (W)
B6 = B1 * B2  # Inventory gain (J)
B7 = B3 * B4  # Jacket energy (J)
B8 = B6 + B7  # Combined source (J)
B9 = B3 * B5  # Mixer energy (J)
B10 = (B8 - B9) / 1000  # Other energy (kJ)
B11 = 1000 * B10 / B3  # Other power (W)

print('Inventory gain (J) = ', format(B6, ".8g"), sep="")
print('Jacket energy (J) = ', format(B7, ".8g"), sep="")
print('Combined source (J) = ', format(B8, ".8g"), sep="")
print('Mixer energy (J) = ', format(B9, ".8g"), sep="")
print('Other energy (kJ) = ', format(B10, ".8g"), sep="")
print('Other power (W) = ', format(B11, ".8g"), sep="")
