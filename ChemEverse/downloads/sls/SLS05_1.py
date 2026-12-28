from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 60  # Dry load (kg/m²)
B2 = 150  # Strength (Pa)
B3 = 0.1  # Gel fraction
B4 = 4  # Exponent
B5 = 9.81 * B1  # Dry weight (Pa)
B6 = B5 * 1000 / 2650  # Buoyancy (Pa)
B7 = B5 - B6  # Base stress (Pa)
B8 = B7 / B2  # Stress ratio
B9 = (1 + B8) ** (1 / B4)  # Concentration factor
B10 = B3 * B9  # Base fraction

print('Dry weight (Pa) = ', format(B5, ".8g"), sep="")
print('Buoyancy (Pa) = ', format(B6, ".8g"), sep="")
print('Base stress (Pa) = ', format(B7, ".8g"), sep="")
print('Stress ratio = ', format(B8, ".8g"), sep="")
print('Concentration factor = ', format(B9, ".8g"), sep="")
print('Base fraction = ', format(B10, ".8g"), sep="")
