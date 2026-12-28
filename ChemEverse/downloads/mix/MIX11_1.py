from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.5  # Mean B (mol/m³)
B2 = 0.9  # Coefficient of variation (–)
B3 = 1.0  # Desired rate constant (1/s)
B4 = 0.2  # Side rate constant (m³/mol/s)
B5 = (B1 * B2) ** 2  # Concentration variance (mol²/m⁶)
B6 = B1 ** 2 + B5  # Second moment (mol²/m⁶)
B7 = B3 * B1  # Desired rate (mol/m³/s)
B8 = B4 * B6  # Side rate (mol/m³/s)
B9 = 100 * B7 / (B7 + B4 * B1 ** 2)  # Ideal selectivity (%)
B10 = 100 * B7 / (B7 + B8)  # Local-field selectivity (%)

print('Concentration variance (mol²/m⁶) = ', format(B5, ".8g"), sep="")
print('Second moment (mol²/m⁶) = ', format(B6, ".8g"), sep="")
print('Desired rate (mol/m³/s) = ', format(B7, ".8g"), sep="")
print('Side rate (mol/m³/s) = ', format(B8, ".8g"), sep="")
print('Ideal selectivity (%) = ', format(B9, ".8g"), sep="")
print('Local-field selectivity (%) = ', format(B10, ".8g"), sep="")
