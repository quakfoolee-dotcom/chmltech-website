from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3000.0  # Wash water (L)
B2 = 200.0  # Feed (mg/L)
B3 = 0.72  # Clearance (1/DV)
B4 = B2 * 2000 / 1000  # Feed mass (g)
B5 = B2 * 2 ** 0.2 * 1000 / 1000  # Wash start mass (g)
B6 = B4 - B5  # First export (g)
B7 = B5 * exp(-B3 * B1 / 1000)  # Final load (g)
B8 = B5 - B7  # Wash export (g)
B9 = 1000 * (B6 + B8) / (1000 + B1)  # Combined effluent (mg/L)

print('Feed mass (g) = ', format(B4, ".8g"), sep="")
print('Wash start mass (g) = ', format(B5, ".8g"), sep="")
print('First export (g) = ', format(B6, ".8g"), sep="")
print('Final load (g) = ', format(B7, ".8g"), sep="")
print('Wash export (g) = ', format(B8, ".8g"), sep="")
print('Combined effluent (mg/L) = ', format(B9, ".8g"), sep="")
