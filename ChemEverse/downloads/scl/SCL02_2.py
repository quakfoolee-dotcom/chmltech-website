from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.75  # Shaft frequency (1/s)
B2 = 0.37  # Rotor diameter (m)
B3 = 930.0  # Liquid density (kg/m³)
B4 = 120.0  # Liquid power (W)
B5 = B1 * B2  # Velocity scale (m/s)
B6 = B3 * B5 ** 2  # Inertial stress scale (Pa)
B7 = B1 * B2 ** 3  # Flow scale (m³/s)
B8 = B6 * B7  # Reference power (W)
B9 = B4 / (2 * pi * B1)  # Liquid torque (N m)
B10 = B4 / B8  # Power number (–)

print('Velocity scale (m/s) = ', format(B5, ".8g"), sep="")
print('Inertial stress scale (Pa) = ', format(B6, ".8g"), sep="")
print('Flow scale (m³/s) = ', format(B7, ".8g"), sep="")
print('Reference power (W) = ', format(B8, ".8g"), sep="")
print('Liquid torque (N m) = ', format(B9, ".8g"), sep="")
print('Power number (–) = ', format(B10, ".8g"), sep="")
