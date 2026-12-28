from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.5  # Trial rate (min⁻¹)
B2 = 2  # Time (min)
B3 = 0.45  # Fraction
B4 = 0.005  # Residual tolerance
B5 = exp(-B1 * B2)  # Initial prediction
B6 = -B2 * B5  # Sensitivity (min)
B7 = B1 + (B3 - B5) / B6  # New rate (min⁻¹)
B8 = log(1 / B3) / B2  # Exact rate (min⁻¹)
B9 = exp(-B7 * B2)  # Revised prediction
B10 = B4 - abs(B3 - B9)  # Tolerance margin

print('Initial prediction = ', format(B5, ".8g"), sep="")
print('Sensitivity (min) = ', format(B6, ".8g"), sep="")
print('New rate (min⁻¹) = ', format(B7, ".8g"), sep="")
print('Exact rate (min⁻¹) = ', format(B8, ".8g"), sep="")
print('Revised prediction = ', format(B9, ".8g"), sep="")
print('Tolerance margin = ', format(B10, ".8g"), sep="")
