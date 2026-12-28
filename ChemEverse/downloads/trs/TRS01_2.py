from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.0  # Temperature gain (K)
B2 = 25.0  # Liquid mass (kg)
B3 = 4.0  # Specific heat (kJ/kg K)
B4 = 20.0  # Wall capacity (kJ/K)
B5 = 240.0  # Export (kJ)
B6 = 90.0  # Duration (s)
B7 = 60.0  # Heat per mole (kJ/mol)
B8 = B2 * B3  # Liquid capacity (kJ/K)
B9 = B8 + B4  # Combined capacity (kJ/K)
B10 = B9 * B1  # Storage (kJ)
B11 = B10 + B5  # Source energy (kJ)
B12 = B11 / B6  # Mean source (kW)
B13 = B11 / B7  # Extent (mol)

print('Liquid capacity (kJ/K) = ', format(B8, ".8g"), sep="")
print('Combined capacity (kJ/K) = ', format(B9, ".8g"), sep="")
print('Storage (kJ) = ', format(B10, ".8g"), sep="")
print('Source energy (kJ) = ', format(B11, ".8g"), sep="")
print('Mean source (kW) = ', format(B12, ".8g"), sep="")
print('Extent (mol) = ', format(B13, ".8g"), sep="")
