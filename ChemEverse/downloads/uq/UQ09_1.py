from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 320  # Anchor (K)
B2 = 5  # Energy change (kJ/mol)
B3 = 0.008314  # Gas constant (kJ/mol/K)
B4 = 30  # Increase (K)
B5 = 0.05  # Log-rate SD
B6 = B2 / (B1 * B3)  # Log factor ratio
B7 = exp(B6)  # Factor ratio
B8 = B1 + B4  # Second temperature (K)
B9 = B6 - B2 / (B3 * B8)  # Log separation
B10 = exp(B9)  # Rate ratio
B11 = abs(B9) / (sqrt(2) * B5)  # Separation (SD)

print('Log factor ratio = ', format(B6, ".8g"), sep="")
print('Factor ratio = ', format(B7, ".8g"), sep="")
print('Second temperature (K) = ', format(B8, ".8g"), sep="")
print('Log separation = ', format(B9, ".8g"), sep="")
print('Rate ratio = ', format(B10, ".8g"), sep="")
print('Separation (SD) = ', format(B11, ".8g"), sep="")
