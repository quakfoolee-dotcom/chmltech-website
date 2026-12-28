from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 100.4  # Raw area (mW K)
B2 = 20.0  # Full width (K)
B3 = 0.02  # Offset (mW)
B4 = 10.0  # Ramp (K/min)
B5 = 12.0  # Mass (mg)
B6 = B2 * B3  # Background (mW K)
B7 = B1 - B6  # Corrected (mW K)
B8 = B4 / 60  # Ramp (K/s)
B9 = B7 / B8  # Energy (mJ)
B10 = B9 / 1000  # Energy (J)
B11 = 1000 * B10 / B5  # Magnitude (J/g)

print('Background (mW K) = ', format(B6, ".8g"), sep="")
print('Corrected (mW K) = ', format(B7, ".8g"), sep="")
print('Ramp (K/s) = ', format(B8, ".8g"), sep="")
print('Energy (mJ) = ', format(B9, ".8g"), sep="")
print('Energy (J) = ', format(B10, ".8g"), sep="")
print('Magnitude (J/g) = ', format(B11, ".8g"), sep="")
