from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.5  # Scale factor (–)
B2 = 370.0  # Pilot speed (rpm)
B3 = 0.23  # Pilot rotor diameter (m)
B4 = 0.595  # Pumping number (–)
B5 = B1 * B3  # Large rotor diameter (m)
B6 = B2 / 60 * B1 ** (-2 / 3)  # Shaft frequency (1/s)
B7 = 1.3 * B6 ** 3 * B5 ** 5  # Fluid power (kW)
B8 = B4 * B6 * B5 ** 3  # Pumped flow (m³/s)
B9 = pi / 4 * (3 * B5) ** 3  # Working volume (m³)
B10 = 4 * B9 / B8  # Four turnovers (s)

print('Large rotor diameter (m) = ', format(B5, ".8g"), sep="")
print('Shaft frequency (1/s) = ', format(B6, ".8g"), sep="")
print('Fluid power (kW) = ', format(B7, ".8g"), sep="")
print('Pumped flow (m³/s) = ', format(B8, ".8g"), sep="")
print('Working volume (m³) = ', format(B9, ".8g"), sep="")
print('Four turnovers (s) = ', format(B10, ".8g"), sep="")
