from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 50  # Initial excess (K)
B2 = 0.5  # Reading SD (K)
B3 = 0.1  # Rate (min⁻¹)
B4 = 3  # Target relative SE (%)
B5 = 1 / B3  # Time (min)
B6 = B1 * exp(-B3 * B5)  # Excess (K)
B7 = B5 * B6  # Sensitivity (K min)
B8 = B2 / B7  # Rate SE (min⁻¹)
B9 = 100 * B8 / B3  # Relative SE (%)
B10 = B4 * B3 * B7 / 100  # Permissible reading SD (K)

print('Time (min) = ', format(B5, ".8g"), sep="")
print('Excess (K) = ', format(B6, ".8g"), sep="")
print('Sensitivity (K min) = ', format(B7, ".8g"), sep="")
print('Rate SE (min⁻¹) = ', format(B8, ".8g"), sep="")
print('Relative SE (%) = ', format(B9, ".8g"), sep="")
print('Permissible reading SD (K) = ', format(B10, ".8g"), sep="")
