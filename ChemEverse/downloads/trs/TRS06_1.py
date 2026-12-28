from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 60.0  # Duration (s)
B2 = 60.0  # Power (W)
B3 = 600.0  # Capacity (J/K)
B4 = 10.0  # Conductance (W/K)
B5 = B3 / B4  # Time constant (s)
B6 = 1 - exp(-B1 / B5)  # Transmitted fraction (1)
B7 = B2 * B6 / B4  # Rise (K)
B8 = B3 * B7  # Stored (J)
B9 = B2 * B1  # Input (J)
B10 = B9 - B8  # Removed (J)

print('Time constant (s) = ', format(B5, ".8g"), sep="")
print('Transmitted fraction (1) = ', format(B6, ".8g"), sep="")
print('Rise (K) = ', format(B7, ".8g"), sep="")
print('Stored (J) = ', format(B8, ".8g"), sep="")
print('Input (J) = ', format(B9, ".8g"), sep="")
print('Removed (J) = ', format(B10, ".8g"), sep="")
