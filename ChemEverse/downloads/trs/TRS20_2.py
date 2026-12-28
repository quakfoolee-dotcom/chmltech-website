from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 10  # Time (min)
B2 = 0.1  # Common rate (1/min)
B3 = 20  # Available rise (K)
B4 = 20  # Capacity (kJ/K)
B5 = B1 * B2  # Scaled time
B6 = exp(-B5)  # Remaining fraction
B7 = B3 * B4  # Initial heat (kJ)
B8 = B6 * B7  # Residual (kJ)
B9 = B8 * B5  # Stored (kJ)
B10 = B7 - B8 - B9  # Export (kJ)

print('Scaled time = ', format(B5, ".8g"), sep="")
print('Remaining fraction = ', format(B6, ".8g"), sep="")
print('Initial heat (kJ) = ', format(B7, ".8g"), sep="")
print('Residual (kJ) = ', format(B8, ".8g"), sep="")
print('Stored (kJ) = ', format(B9, ".8g"), sep="")
print('Export (kJ) = ', format(B10, ".8g"), sep="")
