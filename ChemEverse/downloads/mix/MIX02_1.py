from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3.0  # Speed (1/s)
B2 = 0.25  # Rotor diameter (m)
B3 = 0.3  # Swirl fraction (–)
B4 = 15.0  # Discharge (L/s)
B5 = B2 / 2  # Radius (m)
B6 = 2 * pi * B1 * B5  # Tip speed (m/s)
B7 = B3 * B6  # Tangential speed (m/s)
B8 = B5 * B7  # Specific angular momentum (m²/s)
B9 = B4 * B8  # Fluid torque (N m)
B10 = 2 * pi * B1 * B9  # Fluid power (W)

print('Radius (m) = ', format(B5, ".8g"), sep="")
print('Tip speed (m/s) = ', format(B6, ".8g"), sep="")
print('Tangential speed (m/s) = ', format(B7, ".8g"), sep="")
print('Specific angular momentum (m²/s) = ', format(B8, ".8g"), sep="")
print('Fluid torque (N m) = ', format(B9, ".8g"), sep="")
print('Fluid power (W) = ', format(B10, ".8g"), sep="")
