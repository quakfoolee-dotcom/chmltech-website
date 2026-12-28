from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1200.0  # Heat (kJ)
B2 = 10.0  # Mass (kg)
B3 = 3.0  # Initial Cp (kJ/kg K)
B4 = 20.0  # Slope (J/kg K²)
B5 = B1 / B2  # Specific energy (kJ/kg)
B6 = B4 / 1000  # Slope (kJ/kg K²)
B7 = sqrt(B3 ** 2 + 2 * B6 * B5)  # Final Cp (kJ/kg K)
B8 = (B3 + B7) / 2  # Mean Cp (kJ/kg K)
B9 = B5 / B8  # True model rise (K)
B10 = B5 / B3 - B9  # Excess prediction (K)

print('Specific energy (kJ/kg) = ', format(B5, ".8g"), sep="")
print('Slope (kJ/kg K²) = ', format(B6, ".8g"), sep="")
print('Final Cp (kJ/kg K) = ', format(B7, ".8g"), sep="")
print('Mean Cp (kJ/kg K) = ', format(B8, ".8g"), sep="")
print('True model rise (K) = ', format(B9, ".8g"), sep="")
print('Excess prediction (K) = ', format(B10, ".8g"), sep="")
