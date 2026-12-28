from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 100  # Dry load (kg/m²)
B2 = 150  # Strength (Pa)
B3 = 4  # Exponent
B4 = 0.1  # Gel fraction
B5 = B1 * 9.81 * 1650 / 2650  # Stress (Pa)
B6 = 1 - 1 / B3  # Integral exponent
B7 = ((1 + B5 / B2) ** B6 - 1) / B6  # Dimensionless height
B8 = B7 * B2 / (1650 * 9.81 * B4)  # Height (m)
B9 = B1 / 2650  # Solid depth (m)
B10 = B9 / B8  # Mean fraction

print('Stress (Pa) = ', format(B5, ".8g"), sep="")
print('Integral exponent = ', format(B6, ".8g"), sep="")
print('Dimensionless height = ', format(B7, ".8g"), sep="")
print('Height (m) = ', format(B8, ".8g"), sep="")
print('Solid depth (m) = ', format(B9, ".8g"), sep="")
print('Mean fraction = ', format(B10, ".8g"), sep="")
