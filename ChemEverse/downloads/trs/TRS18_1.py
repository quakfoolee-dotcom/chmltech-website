from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20  # Median (K)
B2 = 0.2  # Heat log SD
B3 = 0.15  # Capacity log SD
B4 = 0.8  # Correlation
B5 = B2 ** 2 + B3 ** 2  # Marginal sum
B6 = 2 * B4 * B2 * B3  # Cross term
B7 = B5 - B6  # Log variance
B8 = sqrt(B7)  # Log SD
B9 = exp(1.644853627 * B8)  # Tail multiplier
B10 = B1 * B9  # Upper quantile (K)

print('Marginal sum = ', format(B5, ".8g"), sep="")
print('Cross term = ', format(B6, ".8g"), sep="")
print('Log variance = ', format(B7, ".8g"), sep="")
print('Log SD = ', format(B8, ".8g"), sep="")
print('Tail multiplier = ', format(B9, ".8g"), sep="")
print('Upper quantile (K) = ', format(B10, ".8g"), sep="")
