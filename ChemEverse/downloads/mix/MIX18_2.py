from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.076  # Grid difference (N m)
B2 = 2.35  # Supplied order (–)
B3 = 1.65  # Fine-grid torque (N m)
B4 = 0.135  # Phase half-range (N m)
B5 = 2 ** B2  # Error multiplier (–)
B6 = B3 + B1  # Medium torque (N m)
B7 = B6 + B5 * B1  # Coarse torque (N m)
B8 = B1 / (B5 - 1)  # Fine correction (N m)
B9 = B3 - B8  # Limit torque (N m)
B10 = B8 / B4  # Error to phase ratio (–)

print('Error multiplier (–) = ', format(B5, ".8g"), sep="")
print('Medium torque (N m) = ', format(B6, ".8g"), sep="")
print('Coarse torque (N m) = ', format(B7, ".8g"), sep="")
print('Fine correction (N m) = ', format(B8, ".8g"), sep="")
print('Limit torque (N m) = ', format(B9, ".8g"), sep="")
print('Error to phase ratio (–) = ', format(B10, ".8g"), sep="")
