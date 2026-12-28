from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 40.0  # Frequency (Hz)
B2 = 2.0  # Full stroke (mm)
B3 = 1.0  # Viscosity (mm²/s)
B4 = 2 * pi * B1  # Angular speed (rad/s)
B5 = B2 / 2000  # Amplitude (m)
B6 = B4 * B5  # Peak speed (m/s)
B7 = sqrt(2 * B3 / 1000000 / B4)  # Depth (m)
B8 = sqrt(2) * B6 / B7  # Peak shear (1/s)
B9 = 1000 * B3 / 1000000 * B8  # Peak stress (Pa)

print('Angular speed (rad/s) = ', format(B4, ".8g"), sep="")
print('Amplitude (m) = ', format(B5, ".8g"), sep="")
print('Peak speed (m/s) = ', format(B6, ".8g"), sep="")
print('Depth (m) = ', format(B7, ".8g"), sep="")
print('Peak shear (1/s) = ', format(B8, ".8g"), sep="")
print('Peak stress (Pa) = ', format(B9, ".8g"), sep="")
