from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 8  # Amplitude (K)
B2 = 4  # Elapsed time (s)
B3 = 4  # Common time (s)
B4 = 0.5  # Position weight
B5 = 0.3  # Noise SD (K)
B6 = 5  # Threshold (SD)
B7 = B2 / B3  # Reduced time
B8 = B7 * exp(-B7)  # Filtered fraction
B9 = B1 * B8  # Unweighted signal (K)
B10 = B4 * B9  # Reading contribution (K)
B11 = B10 / B5  # Signal ratio (SD)
B12 = B11 - B6  # Margin (SD)

print('Reduced time = ', format(B7, ".8g"), sep="")
print('Filtered fraction = ', format(B8, ".8g"), sep="")
print('Unweighted signal (K) = ', format(B9, ".8g"), sep="")
print('Reading contribution (K) = ', format(B10, ".8g"), sep="")
print('Signal ratio (SD) = ', format(B11, ".8g"), sep="")
print('Margin (SD) = ', format(B12, ".8g"), sep="")
