from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 60.0  # Initial load (g)
B2 = 100.0  # Final liquid (L)
B3 = 50.0  # Liquid assay (mg/L)
B4 = 10.0  # Dry solids (kg)
B5 = 1.8  # Surface assay (g/kg)
B6 = B2 * B3 / 1000  # Mobile load (g)
B7 = B4 * B5  # Bound load (g)
B8 = B6 + B7  # Residual (g)
B9 = B1 - B8  # Export inferred (g)
B10 = B9 - 35  # Unclosed mass (g)
B11 = 100 * B10 / B1  # Relative gap (%)

print('Mobile load (g) = ', format(B6, ".8g"), sep="")
print('Bound load (g) = ', format(B7, ".8g"), sep="")
print('Residual (g) = ', format(B8, ".8g"), sep="")
print('Export inferred (g) = ', format(B9, ".8g"), sep="")
print('Unclosed mass (g) = ', format(B10, ".8g"), sep="")
print('Relative gap (%) = ', format(B11, ".8g"), sep="")
