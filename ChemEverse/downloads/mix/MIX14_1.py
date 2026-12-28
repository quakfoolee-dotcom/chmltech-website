from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 500.0  # Diameter (µm)
B2 = 0.25  # Impeller diameter (m)
B3 = 10.0  # Solids per 100 kg liquid (kg)
B4 = 6.0  # Speed (1/s)
B5 = B1 / 1000000  # SI diameter (m)
B6 = 9.81 * (2500 - 1000) / 1000  # Reduced gravity (m/s²)
B7 = 1e-06 ** 0.1 * B6 ** 0.45  # Fluid factor (m^0.65/s)
B8 = B5 ** 0.2 * B3 ** 0.13  # Solids factor (m^0.2)
B9 = 5 * B7 * B8 / B2 ** 0.85  # Suspension speed (1/s)
B10 = B4 / B9  # Speed ratio (–)

print('SI diameter (m) = ', format(B5, ".8g"), sep="")
print('Reduced gravity (m/s²) = ', format(B6, ".8g"), sep="")
print('Fluid factor (m^0.65/s) = ', format(B7, ".8g"), sep="")
print('Solids factor (m^0.2) = ', format(B8, ".8g"), sep="")
print('Suspension speed (1/s) = ', format(B9, ".8g"), sep="")
print('Speed ratio (–) = ', format(B10, ".8g"), sep="")
