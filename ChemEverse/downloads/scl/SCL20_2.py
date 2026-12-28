from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 11000.0  # Working volume (L)
B2 = 7.4  # Feed solids (%)
B3 = 23.0  # Net permeate flux (L/m²/h)
B4 = 660.0  # Dryer evaporation rate (kg/h)
B5 = B1 * B2 / 100  # Dry solids (kg)
B6 = B5 / 0.2  # Concentrate mass (kg)
B7 = B1 - B6  # Permeate removed (L)
B8 = B7 / (100 * B3)  # Filtration time (h)
B9 = (B6 - B5 / 0.95) / B4  # Drying time (h)
B10 = 2 + B8 + B9  # Serial cycle time (h)

print('Dry solids (kg) = ', format(B5, ".8g"), sep="")
print('Concentrate mass (kg) = ', format(B6, ".8g"), sep="")
print('Permeate removed (L) = ', format(B7, ".8g"), sep="")
print('Filtration time (h) = ', format(B8, ".8g"), sep="")
print('Drying time (h) = ', format(B9, ".8g"), sep="")
print('Serial cycle time (h) = ', format(B10, ".8g"), sep="")
