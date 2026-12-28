from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 50.0  # Delivered (mol)
B2 = 1000.0  # Recorded heat (kJ)
B3 = 40.0  # Molar release (kJ/mol)
B4 = 120.0  # Plan (mol)
B5 = 40.0  # Initial capacity (kJ/K)
B6 = B2 / B3  # Consumed (mol)
B7 = B1 - B6  # Residual (mol)
B8 = 100 * B7 / B4  # Plan fraction (%)
B9 = B5 + 0.5 * B1  # Capacity (kJ/K)
B10 = B7 * B3  # Residual heat (kJ)
B11 = B10 / B9  # Rise (K)

print('Consumed (mol) = ', format(B6, ".8g"), sep="")
print('Residual (mol) = ', format(B7, ".8g"), sep="")
print('Plan fraction (%) = ', format(B8, ".8g"), sep="")
print('Capacity (kJ/K) = ', format(B9, ".8g"), sep="")
print('Residual heat (kJ) = ', format(B10, ".8g"), sep="")
print('Rise (K) = ', format(B11, ".8g"), sep="")
