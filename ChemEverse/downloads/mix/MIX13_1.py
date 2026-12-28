from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1.0  # Torque (N m)
B2 = 25.0  # Yield stress (Pa)
B3 = 1.0  # Height ratio (–)
B4 = 0.5  # Tank diameter (m)
B5 = pi * B3 / 2  # Side coefficient (–)
B6 = pi / 6  # End coefficient (–)
B7 = B5 + B6  # Torque factor (–)
B8 = (B1 / (B7 * B2)) ** (1 / 3)  # Free cavern diameter (m)
B9 = B7 * B2 * B4 ** 3  # Wall torque (N m)
B10 = B8 / B4  # Diameter ratio (–)

print('Side coefficient (–) = ', format(B5, ".8g"), sep="")
print('End coefficient (–) = ', format(B6, ".8g"), sep="")
print('Torque factor (–) = ', format(B7, ".8g"), sep="")
print('Free cavern diameter (m) = ', format(B8, ".8g"), sep="")
print('Wall torque (N m) = ', format(B9, ".8g"), sep="")
print('Diameter ratio (–) = ', format(B10, ".8g"), sep="")
