from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.5  # Speed (1/s)
B2 = 1.1  # Viscosity (Pa s)
B3 = 0.22  # Diameter (m)
B4 = 60.0  # Laminar coefficient (–)
B5 = 1000 * B1 * B3 ** 2 / B2  # Reynolds number (–)
B6 = B4 / B5  # Viscous contribution (–)
B7 = B6 + 1.2  # Blended power number (–)
B8 = 100 * B6 / B7  # Viscous share (%)
B9 = B7 * 1000 * B1 ** 3 * B3 ** 5  # Power (W)
B10 = B9 / (2 * pi * B1)  # Torque (N m)

print('Reynolds number (–) = ', format(B5, ".8g"), sep="")
print('Viscous contribution (–) = ', format(B6, ".8g"), sep="")
print('Blended power number (–) = ', format(B7, ".8g"), sep="")
print('Viscous share (%) = ', format(B8, ".8g"), sep="")
print('Power (W) = ', format(B9, ".8g"), sep="")
print('Torque (N m) = ', format(B10, ".8g"), sep="")
