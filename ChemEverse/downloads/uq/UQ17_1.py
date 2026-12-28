from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.81  # First RSS ((mg/g)²)
B2 = 0.54  # Second RSS ((mg/g)²)
B3 = 0.3  # Error SD (mg/g)
B4 = 8  # Observations
B5 = 2  # Required BIC gain
B6 = B1 - B2  # RSS decrease ((mg/g)²)
B7 = B6 / B3 ** 2  # Scaled gain
B8 = 2 - B7  # AIC difference
B9 = log(B4)  # BIC penalty
B10 = B9 - B7  # BIC difference
B11 = B5 + B10  # Required gain shortfall

print('RSS decrease ((mg/g)²) = ', format(B6, ".8g"), sep="")
print('Scaled gain = ', format(B7, ".8g"), sep="")
print('AIC difference = ', format(B8, ".8g"), sep="")
print('BIC penalty = ', format(B9, ".8g"), sep="")
print('BIC difference = ', format(B10, ".8g"), sep="")
print('Required gain shortfall = ', format(B11, ".8g"), sep="")
