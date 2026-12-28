from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.7  # Trial clearance (1/DV)
B2 = 0.672666667  # Fitted clearance (1/DV)
B3 = 0.05  # Log SD (1)
B4 = B1 - B2  # Slope gap (1/DV)
B5 = 2 * B4  # Offset change (1)
B6 = -0.042444444 + B5  # Best offset (1)
B7 = B3 / sqrt(15)  # Slope SE (1/DV)
B8 = B4 / B7  # Standardized gap (1)
B9 = B8 ** 2  # Profile increase (1)

print('Slope gap (1/DV) = ', format(B4, ".8g"), sep="")
print('Offset change (1) = ', format(B5, ".8g"), sep="")
print('Best offset (1) = ', format(B6, ".8g"), sep="")
print('Slope SE (1/DV) = ', format(B7, ".8g"), sep="")
print('Standardized gap (1) = ', format(B8, ".8g"), sep="")
print('Profile increase (1) = ', format(B9, ".8g"), sep="")
