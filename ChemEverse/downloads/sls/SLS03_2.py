from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.45  # Speed A (mm/s)
B2 = 1.42  # Speed B (mm/s)
B3 = 0.1  # Fraction A
B4 = 0.2  # Fraction B
B5 = B1 / B2  # Speed ratio
B6 = (1 - B3) / (1 - B4)  # Void ratio
B7 = log(B5) / log(B6)  # Exponent
B8 = B1 / (1 - B3) ** B7  # Free speed (mm/s)
B9 = 1 / (1 + B7)  # Peak fraction
B10 = B9 * B8 * (1 - B9) ** B7  # Peak flux (mm/s)

print('Speed ratio = ', format(B5, ".8g"), sep="")
print('Void ratio = ', format(B6, ".8g"), sep="")
print('Exponent = ', format(B7, ".8g"), sep="")
print('Free speed (mm/s) = ', format(B8, ".8g"), sep="")
print('Peak fraction = ', format(B9, ".8g"), sep="")
print('Peak flux (mm/s) = ', format(B10, ".8g"), sep="")
