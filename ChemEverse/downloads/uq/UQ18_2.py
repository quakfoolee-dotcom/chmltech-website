from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2  # Covariance ((kg/h)²)
B2 = 5  # Observation variance ((kg/h)²)
B3 = 32  # Target mean (kg/h)
B4 = 3  # Innovation (kg/h)
B5 = 4  # Target variance ((kg/h)²)
B6 = 30  # Threshold (kg/h)
B7 = B1 / B2  # Weight
B8 = B4 * B7  # Correction (kg/h)
B9 = B3 + B8  # Updated mean (kg/h)
B10 = sqrt(B5 - B1 * B7)  # Updated SD (kg/h)
B11 = B9 - 1.96 * B10  # Lower endpoint (kg/h)
B12 = B11 - B6  # Margin (kg/h)

print('Weight = ', format(B7, ".8g"), sep="")
print('Correction (kg/h) = ', format(B8, ".8g"), sep="")
print('Updated mean (kg/h) = ', format(B9, ".8g"), sep="")
print('Updated SD (kg/h) = ', format(B10, ".8g"), sep="")
print('Lower endpoint (kg/h) = ', format(B11, ".8g"), sep="")
print('Margin (kg/h) = ', format(B12, ".8g"), sep="")
