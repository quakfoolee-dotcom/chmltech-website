from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2  # Pressure coefficient
B2 = 4  # Composition coefficient
B3 = 9  # Interaction coefficient
B4 = 0.6  # Screening threshold
B5 = B1 ** 2 / 3  # Pressure variance
B6 = B3 ** 2 / 9  # Interaction variance
B7 = B5 + B2 ** 2 / 3 + B6  # Total variance
B8 = B5 / B7  # Pressure main
B9 = (B5 + B6) / B7  # Pressure total
B10 = B9 - B4  # Excess above threshold

print('Pressure variance = ', format(B5, ".8g"), sep="")
print('Interaction variance = ', format(B6, ".8g"), sep="")
print('Total variance = ', format(B7, ".8g"), sep="")
print('Pressure main = ', format(B8, ".8g"), sep="")
print('Pressure total = ', format(B9, ".8g"), sep="")
print('Excess above threshold = ', format(B10, ".8g"), sep="")
