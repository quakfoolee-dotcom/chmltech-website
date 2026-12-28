from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5.0  # Heat input (kW)
B2 = 0.5  # Exchange rate (kg/s)
B3 = 1.5  # Cooler conductance (kW/K)
B4 = 25.0  # Coolant temperature (°C)
B5 = 4 * B2  # Exchange conductance (kW/K)
B6 = B1 / B5  # Local rise (K)
B7 = B1 / B3  # Cooler approach (K)
B8 = B4 + B7  # Cooled zone (°C)
B9 = B8 + B6 / 2  # Mean temperature (°C)
B10 = B8 + B6  # Hot zone (°C)

print('Exchange conductance (kW/K) = ', format(B5, ".8g"), sep="")
print('Local rise (K) = ', format(B6, ".8g"), sep="")
print('Cooler approach (K) = ', format(B7, ".8g"), sep="")
print('Cooled zone (°C) = ', format(B8, ".8g"), sep="")
print('Mean temperature (°C) = ', format(B9, ".8g"), sep="")
print('Hot zone (°C) = ', format(B10, ".8g"), sep="")
