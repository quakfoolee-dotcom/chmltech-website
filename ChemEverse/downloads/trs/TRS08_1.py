from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5.0  # Half-window (K)
B2 = 10.0  # Ramp (K/min)
B3 = 10.0  # Mass (mg)
B4 = 60.0  # Magnitude (J/g)
B5 = 0.02  # Residue (mW)
B6 = min(1, B1 / 10)  # Capped ratio (1)
B7 = B6 * (2 - B6)  # Captured fraction (1)
B8 = 120 * B1 / B2  # Time (s)
B9 = B3 * B4 * B7  # True area captured (mJ)
B10 = B5 * B8  # Background area (mJ)
B11 = (B9 + B10) / B3  # Reported (J/g)

print('Capped ratio (1) = ', format(B6, ".8g"), sep="")
print('Captured fraction (1) = ', format(B7, ".8g"), sep="")
print('Time (s) = ', format(B8, ".8g"), sep="")
print('True area captured (mJ) = ', format(B9, ".8g"), sep="")
print('Background area (mJ) = ', format(B10, ".8g"), sep="")
print('Reported (J/g) = ', format(B11, ".8g"), sep="")
