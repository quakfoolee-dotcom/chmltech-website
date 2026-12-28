from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 240  # Initial count (millions/L)
B2 = 40  # Final count (millions/L)
B3 = 10  # Time (min)
B4 = 12  # Gradient (1/s)
B5 = 0.001  # Volume fraction
B6 = B1 / B2  # Mass ratio
B7 = B6 - 1  # Net growth
B8 = 60 * B3  # Exposure (s)
B9 = B4 * B8  # Accumulated strain
B10 = 4 * B9 * B5 / pi  # Ideal growth
B11 = B7 / B10  # Efficiency

print('Mass ratio = ', format(B6, ".8g"), sep="")
print('Net growth = ', format(B7, ".8g"), sep="")
print('Exposure (s) = ', format(B8, ".8g"), sep="")
print('Accumulated strain = ', format(B9, ".8g"), sep="")
print('Ideal growth = ', format(B10, ".8g"), sep="")
print('Efficiency = ', format(B11, ".8g"), sep="")
