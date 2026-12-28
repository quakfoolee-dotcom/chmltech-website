from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 25  # Meter 1 (mg/L)
B2 = 37  # Meter 2 (mg/L)
B3 = 3  # SD 1 (mg/L)
B4 = 4  # SD 2 (mg/L)
B5 = 1.96  # Screen multiplier
B6 = B2 - B1  # Signed gap (mg/L)
B7 = sqrt(B3 ** 2 + B4 ** 2)  # Gap SD (mg/L)
B8 = abs(B6) / B7  # Absolute gap (SD)
B9 = B5 * B7  # Gap limit (mg/L)
B10 = B8 / B5  # Screen ratio
B11 = max(0, abs(B6) - B9)  # Excess gap (mg/L)

print('Signed gap (mg/L) = ', format(B6, ".8g"), sep="")
print('Gap SD (mg/L) = ', format(B7, ".8g"), sep="")
print('Absolute gap (SD) = ', format(B8, ".8g"), sep="")
print('Gap limit (mg/L) = ', format(B9, ".8g"), sep="")
print('Screen ratio = ', format(B10, ".8g"), sep="")
print('Excess gap (mg/L) = ', format(B11, ".8g"), sep="")
