from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 6.0  # First assay (g/L)
B2 = 2.0  # Second assay (g/L)
B3 = 100.0  # Fraction size (L)
B4 = 100.0  # Holdup (L)
B5 = 10.0  # Initial assay (g/L)
B6 = 250.0  # Dry cake (kg)
B7 = B4 * B5  # Initial mass (g)
B8 = B1 * B3  # First removal (g)
B9 = B2 * B3  # Second removal (g)
B10 = B8 + B9  # Total removal (g)
B11 = B7 - B10  # Retained mass (g)
B12 = B11 / B6  # Product assay (g/kg)

print('Initial mass (g) = ', format(B7, ".8g"), sep="")
print('First removal (g) = ', format(B8, ".8g"), sep="")
print('Second removal (g) = ', format(B9, ".8g"), sep="")
print('Total removal (g) = ', format(B10, ".8g"), sep="")
print('Retained mass (g) = ', format(B11, ".8g"), sep="")
print('Product assay (g/kg) = ', format(B12, ".8g"), sep="")
