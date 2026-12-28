from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2  # Film SD
B2 = 1  # Wall SD
B3 = 20  # Budget
B4 = 0.5  # Maximum SE
B5 = B3 * B1 ** 2 / (B1 ** 2 + B2 ** 2)  # Continuous film count
B6 = B3 - B5  # Continuous wall count
B7 = B1 ** 2 / B5  # Common variance
B8 = sqrt(B7)  # Worst SE
B9 = max(B1, B2) * sqrt(2 / B3)  # Equal-count worst SE
B10 = B4 - B8  # Margin against limit

print('Continuous film count = ', format(B5, ".8g"), sep="")
print('Continuous wall count = ', format(B6, ".8g"), sep="")
print('Common variance = ', format(B7, ".8g"), sep="")
print('Worst SE = ', format(B8, ".8g"), sep="")
print('Equal-count worst SE = ', format(B9, ".8g"), sep="")
print('Margin against limit = ', format(B10, ".8g"), sep="")
