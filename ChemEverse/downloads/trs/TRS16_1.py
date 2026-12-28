from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4  # Time scale (min)
B2 = 1  # Feedback
B3 = 1  # Cubic coefficient
B4 = 1  # Coordinate
B5 = B2 * B4  # Linear share
B6 = B3 * B4 ** 3  # Cubic share
B7 = B6 - B5  # Required bias
B8 = (B2 - 3 * B3 * B4 ** 2) / B1  # Exponent (1/min)
B9 = exp(B8)  # One-minute gain
B10 = log(0.1) / B8  # Time to one tenth (min)

print('Linear share = ', format(B5, ".8g"), sep="")
print('Cubic share = ', format(B6, ".8g"), sep="")
print('Required bias = ', format(B7, ".8g"), sep="")
print('Exponent (1/min) = ', format(B8, ".8g"), sep="")
print('One-minute gain = ', format(B9, ".8g"), sep="")
print('Time to one tenth (min) = ', format(B10, ".8g"), sep="")
