from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 120.0  # Duration (s)
B2 = 0.2  # Extent rate (mol/s)
B3 = -50.0  # Reaction enthalpy (kJ/mol)
B4 = 120.0  # Capacity (kJ/K)
B5 = 1.0  # Conductance (kW/K)
B6 = -B2 * B3  # Thermal power (kW)
B7 = B4 / B5  # Time constant (s)
B8 = B6 / B5 * (1 - exp(-B1 / B7))  # Rise (K)
B9 = B5 * B8  # Final duty (kW)
B10 = B4 * B8  # Storage (kJ)
B11 = B6 * B1 - B10  # Jacket export (kJ)

print('Thermal power (kW) = ', format(B6, ".8g"), sep="")
print('Time constant (s) = ', format(B7, ".8g"), sep="")
print('Rise (K) = ', format(B8, ".8g"), sep="")
print('Final duty (kW) = ', format(B9, ".8g"), sep="")
print('Storage (kJ) = ', format(B10, ".8g"), sep="")
print('Jacket export (kJ) = ', format(B11, ".8g"), sep="")
