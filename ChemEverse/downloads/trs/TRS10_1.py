from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.2  # Span (1)
B2 = 4.0  # Rate ratio (1)
B3 = 3.0  # Center (1)
B4 = -4.0  # Mean log rate (1)
B5 = 0.1  # Log SD (1)
B6 = log(B2)  # Log contrast (1)
B7 = -B6 / B1  # Slope (1)
B8 = -8.314 * B7  # Fitted energy (kJ/mol)
B9 = B4 - B7 * B3  # Log prefactor (1)
B10 = sqrt(2) * B5 / B1  # Slope SE (1)
B11 = 8.314 * B10  # Energy SE (kJ/mol)

print('Log contrast (1) = ', format(B6, ".8g"), sep="")
print('Slope (1) = ', format(B7, ".8g"), sep="")
print('Fitted energy (kJ/mol) = ', format(B8, ".8g"), sep="")
print('Log prefactor (1) = ', format(B9, ".8g"), sep="")
print('Slope SE (1) = ', format(B10, ".8g"), sep="")
print('Energy SE (kJ/mol) = ', format(B11, ".8g"), sep="")
