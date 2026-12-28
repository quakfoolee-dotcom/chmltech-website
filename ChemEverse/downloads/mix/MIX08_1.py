from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.5  # Downstream distance (m)
B2 = 45.0  # Eddy diffusivity (mm²/s)
B3 = 0.3  # Transport speed (m/s)
B4 = 5.0  # Initial width (mm)
B5 = B1 / B3  # Travel time (s)
B6 = 2 * B2 * B5  # Added variance (mm²)
B7 = B4 ** 2 + B6  # Final variance (mm²)
B8 = sqrt(B7)  # Plume width (mm)
B9 = sqrt(2 * log(2)) * B8  # Half-height radius (mm)
B10 = 100 * B4 ** 2 / B7  # Retained peak (%)

print('Travel time (s) = ', format(B5, ".8g"), sep="")
print('Added variance (mm²) = ', format(B6, ".8g"), sep="")
print('Final variance (mm²) = ', format(B7, ".8g"), sep="")
print('Plume width (mm) = ', format(B8, ".8g"), sep="")
print('Half-height radius (mm) = ', format(B9, ".8g"), sep="")
print('Retained peak (%) = ', format(B10, ".8g"), sep="")
