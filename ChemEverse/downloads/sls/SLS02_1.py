from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20  # Diameter (µm)
B2 = 1  # Viscosity (mPa s)
B3 = 1650  # Contrast (kg/m³)
B4 = 1  # Fall (m)
B5 = B1 / 1000000  # Diameter (m)
B6 = B2 / 1000  # Viscosity (Pa s)
B7 = B3 * 9.81 * B5 ** 2 / (18 * B6)  # Stokes speed (m/s)
B8 = 1000 * B7 * B5 / B6  # Trial Reynolds number
B9 = 1 + 0.15 * B8 ** 0.687  # Trial drag factor
B10 = B4 / B7  # Stokes time (s)

print('Diameter (m) = ', format(B5, ".8g"), sep="")
print('Viscosity (Pa s) = ', format(B6, ".8g"), sep="")
print('Stokes speed (m/s) = ', format(B7, ".8g"), sep="")
print('Trial Reynolds number = ', format(B8, ".8g"), sep="")
print('Trial drag factor = ', format(B9, ".8g"), sep="")
print('Stokes time (s) = ', format(B10, ".8g"), sep="")
