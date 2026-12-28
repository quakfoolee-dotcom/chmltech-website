from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 400  # Replicates
B2 = 0.025  # Tail probability
B3 = 0.1  # Relative SE target
B4 = B1 * B2  # Expected count
B5 = sqrt(B4 * (1 - B2))  # Count SD
B6 = B5 / B1  # Probability SE
B7 = 100 * B6 / B2  # Relative SE (%)
B8 = (1 - B2) / (B2 * B3 ** 2)  # Required draws before rounding
B9 = max(0, B8 - B1)  # Extra draws before rounding

print('Expected count = ', format(B4, ".8g"), sep="")
print('Count SD = ', format(B5, ".8g"), sep="")
print('Probability SE = ', format(B6, ".8g"), sep="")
print('Relative SE (%) = ', format(B7, ".8g"), sep="")
print('Required draws before rounding = ', format(B8, ".8g"), sep="")
print('Extra draws before rounding = ', format(B9, ".8g"), sep="")
