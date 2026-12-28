from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1200.0  # Speed (rpm)
B2 = 5.0  # Feed (m³/h)
B3 = 13.195  # Volume (L)
B4 = 1.5  # Viscosity (mPa s)
B5 = 1500.0  # Density excess (kg/m³)
B6 = 6.0  # Diameter (μm)
B7 = pi * B1 / 30  # Angular speed (rad/s)
B8 = 3.6 * B3 / B2  # Residence (s)
B9 = B5 * B6 ** 2 * B7 ** 2 / (18000000000 * B4)  # Rate (1/s)
B10 = B8 * B9  # Drift number
B11 = 100 * min(1, (1 - exp(-2 * B10)) / 0.84)  # Capture (%)
B12 = B6 * sqrt(-log(0.58) / (2 * B10))  # Cut (μm)

print('Angular speed (rad/s) = ', format(B7, ".8g"), sep="")
print('Residence (s) = ', format(B8, ".8g"), sep="")
print('Rate (1/s) = ', format(B9, ".8g"), sep="")
print('Drift number = ', format(B10, ".8g"), sep="")
print('Capture (%) = ', format(B11, ".8g"), sep="")
print('Cut (μm) = ', format(B12, ".8g"), sep="")
