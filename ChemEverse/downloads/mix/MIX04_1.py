from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.0  # Speed (1/s)
B2 = 0.25  # Diameter (m)
B3 = 2.0  # Power number (–)
B4 = 0.6  # Pumping number (–)
B5 = B3 * 1000 * B1 ** 3 * B2 ** 5  # Power (W)
B6 = B4 * B1 * B2 ** 3  # Discharge (m³/s)
B7 = B5 / (2 * pi * B1)  # Torque (N m)
B8 = pi * B1 * B2  # Tip speed (m/s)
B9 = B5 / B6  # Specific pumping work (J/m³)
B10 = 1000 / B9  # Pumping per watt (L/J)

print('Power (W) = ', format(B5, ".8g"), sep="")
print('Discharge (m³/s) = ', format(B6, ".8g"), sep="")
print('Torque (N m) = ', format(B7, ".8g"), sep="")
print('Tip speed (m/s) = ', format(B8, ".8g"), sep="")
print('Specific pumping work (J/m³) = ', format(B9, ".8g"), sep="")
print('Pumping per watt (L/J) = ', format(B10, ".8g"), sep="")
