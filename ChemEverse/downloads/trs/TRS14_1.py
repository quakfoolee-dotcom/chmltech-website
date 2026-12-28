from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 60.0  # Pulse length (s)
B2 = 5.0  # Power (kW)
B3 = 100.0  # Capacity (kJ/K)
B4 = 0.2  # Local share (1)
B5 = 1.0  # Exchange (kW/K)
B6 = B1 * B2  # Pulse energy (kJ)
B7 = B6 / B3  # Mean rise (K)
B8 = B4 * (1 - B4) * B3 / B5  # Exchange time (s)
B9 = B2 * (1 - B4) / B5  # Limiting contrast (K)
B10 = B9 * (1 - exp(-B1 / B8))  # Actual contrast (K)
B11 = B7 + (1 - B4) * B10  # Source-zone rise (K)

print('Pulse energy (kJ) = ', format(B6, ".8g"), sep="")
print('Mean rise (K) = ', format(B7, ".8g"), sep="")
print('Exchange time (s) = ', format(B8, ".8g"), sep="")
print('Limiting contrast (K) = ', format(B9, ".8g"), sep="")
print('Actual contrast (K) = ', format(B10, ".8g"), sep="")
print('Source-zone rise (K) = ', format(B11, ".8g"), sep="")
