from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2  # Film SD
B2 = 1  # Wall SD
B3 = 24  # Budget
B4 = 12  # Existing film count
B5 = B1 / (B1 + B2)  # Film fraction
B6 = B3 * B5  # Continuous film allocation
B7 = B3 - B6  # Continuous wall allocation
B8 = B1 ** 2 / B6 + B2 ** 2 / B7  # Minimum continuous trace
B9 = B1 ** 2 / B4 + B2 ** 2 / (B3 - B4)  # Existing trace
B10 = 100 * (1 - B8 / B9)  # Trace reduction (%)

print('Film fraction = ', format(B5, ".8g"), sep="")
print('Continuous film allocation = ', format(B6, ".8g"), sep="")
print('Continuous wall allocation = ', format(B7, ".8g"), sep="")
print('Minimum continuous trace = ', format(B8, ".8g"), sep="")
print('Existing trace = ', format(B9, ".8g"), sep="")
print('Trace reduction (%) = ', format(B10, ".8g"), sep="")
