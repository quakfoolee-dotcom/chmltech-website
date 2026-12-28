from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.0  # Feed (mol/min)
B2 = 20.0  # Time (min)
B3 = 0.1  # Rate (1/min)
B4 = 40.0  # Initial capacity (kJ/K)
B5 = 40.0  # Heat release (kJ/mol)
B6 = 25.0  # Process temperature (°C)
B7 = B1 * B2  # Delivered (mol)
B8 = B1 / B3 * (1 - exp(-B3 * B2))  # Residual (mol)
B9 = B4 + 0.5 * B7  # Capacity (kJ/K)
B10 = B5 * B8  # Remaining heat (kJ)
B11 = B10 / B9  # Rise (K)
B12 = B6 + B11  # Endpoint (°C)

print('Delivered (mol) = ', format(B7, ".8g"), sep="")
print('Residual (mol) = ', format(B8, ".8g"), sep="")
print('Capacity (kJ/K) = ', format(B9, ".8g"), sep="")
print('Remaining heat (kJ) = ', format(B10, ".8g"), sep="")
print('Rise (K) = ', format(B11, ".8g"), sep="")
print('Endpoint (°C) = ', format(B12, ".8g"), sep="")
