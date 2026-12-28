from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.0  # Dose (DV)
B2 = 4.0  # Cycles (1)
B3 = 0.72  # Clearance (1/DV)
B4 = 300.0  # Volume (L)
B5 = B1 * B4 / B2  # Water per cycle (L)
B6 = B4 + B5  # Peak volume (L)
B7 = (B4 / B6) ** B3  # Cycle ratio (1)
B8 = 100 * B7 ** B2  # Cyclic residue (%)
B9 = 100 * exp(-B1 * B3)  # Continuous residue (%)
B10 = B8 - B9  # Gap (points)

print('Water per cycle (L) = ', format(B5, ".8g"), sep="")
print('Peak volume (L) = ', format(B6, ".8g"), sep="")
print('Cycle ratio (1) = ', format(B7, ".8g"), sep="")
print('Cyclic residue (%) = ', format(B8, ".8g"), sep="")
print('Continuous residue (%) = ', format(B9, ".8g"), sep="")
print('Gap (points) = ', format(B10, ".8g"), sep="")
