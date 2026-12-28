from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 200.0  # Feed (mg/L)
B2 = 40.0  # Area (m²)
B3 = 30.0  # Initial flux (L/(m² h))
B4 = 0.25  # Decay (1/h)
B5 = 0.72  # Clearance (1/DV)
B6 = B1 * 2 ** 0.2  # Wash start (mg/L)
B7 = log(B6 / 30) / B5  # Dose (DV)
B8 = 1000 * B7  # Water (L)
B9 = B4 * B8 / (B2 * B3)  # Dimensionless time term (1)
B10 = (exp(B9) - 1) / B4  # Wash time (h)
B11 = B10 + 1.5  # Cycle time (h)

print('Wash start (mg/L) = ', format(B6, ".8g"), sep="")
print('Dose (DV) = ', format(B7, ".8g"), sep="")
print('Water (L) = ', format(B8, ".8g"), sep="")
print('Dimensionless time term (1) = ', format(B9, ".8g"), sep="")
print('Wash time (h) = ', format(B10, ".8g"), sep="")
print('Cycle time (h) = ', format(B11, ".8g"), sep="")
