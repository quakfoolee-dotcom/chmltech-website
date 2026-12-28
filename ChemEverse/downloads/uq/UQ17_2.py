from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 11  # Capacity (mg/g)
B2 = 0.5  # Slope (mg/g)
B3 = 2  # Affinity
B4 = 8  # Challenge code
B5 = 14  # Reference (mg/g)
B6 = 0.5  # Tolerance (mg/g)
B7 = B3 * B4 / (1 + B3 * B4)  # Occupancy
B8 = B1 * B7  # Saturation (mg/g)
B9 = B2 * B4  # Partition (mg/g)
B10 = B8 + B9  # Uptake (mg/g)
B11 = abs(B10 - B5)  # Error (mg/g)
B12 = B6 - B11  # Margin (mg/g)

print('Occupancy = ', format(B7, ".8g"), sep="")
print('Saturation (mg/g) = ', format(B8, ".8g"), sep="")
print('Partition (mg/g) = ', format(B9, ".8g"), sep="")
print('Uptake (mg/g) = ', format(B10, ".8g"), sep="")
print('Error (mg/g) = ', format(B11, ".8g"), sep="")
print('Margin (mg/g) = ', format(B12, ".8g"), sep="")
