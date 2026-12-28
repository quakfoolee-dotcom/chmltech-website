from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 40.0  # Reagent (mol)
B2 = 2.0  # Coefficient (mol/mol)
B3 = 60.0  # Release (kJ/mol extent)
B4 = 0.5  # Conversion (1)
B5 = 20.0  # Mass (kg)
B6 = 3.0  # Specific heat (kJ/kg K)
B7 = B1 / B2  # Maximum extent (mol)
B8 = B7 * B3  # Potential (kJ)
B9 = B7 * B4  # Actual extent (mol)
B10 = B9 * B3  # Heat released (kJ)
B11 = B5 * B6  # Capacity (kJ/K)
B12 = B10 / B11  # Rise (K)

print('Maximum extent (mol) = ', format(B7, ".8g"), sep="")
print('Potential (kJ) = ', format(B8, ".8g"), sep="")
print('Actual extent (mol) = ', format(B9, ".8g"), sep="")
print('Heat released (kJ) = ', format(B10, ".8g"), sep="")
print('Capacity (kJ/K) = ', format(B11, ".8g"), sep="")
print('Rise (K) = ', format(B12, ".8g"), sep="")
