from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 320  # Anchor (K)
B2 = 20  # Increase (K)
B3 = 0.05  # Log-rate SD
B4 = 5  # Energy gap (kJ/mol)
B5 = 3  # Replicates per level
B6 = 2  # Required separation (SE)
B7 = 1 / B1 - 1 / (B1 + B2)  # Reciprocal gap (1/K)
B8 = sqrt(2) * B3  # Difference SD
B9 = B8 * 0.008314 / B7  # Energy SE (kJ/mol)
B10 = B4 / B9  # Initial separation (SE)
B11 = B9 / sqrt(B5)  # Repeated SE (kJ/mol)
B12 = B4 / B11 - B6  # Separation margin (SE)

print('Reciprocal gap (1/K) = ', format(B7, ".8g"), sep="")
print('Difference SD = ', format(B8, ".8g"), sep="")
print('Energy SE (kJ/mol) = ', format(B9, ".8g"), sep="")
print('Initial separation (SE) = ', format(B10, ".8g"), sep="")
print('Repeated SE (kJ/mol) = ', format(B11, ".8g"), sep="")
print('Separation margin (SE) = ', format(B12, ".8g"), sep="")
