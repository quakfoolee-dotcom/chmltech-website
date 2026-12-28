from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1.5  # Pair SD (µm)
B2 = 1.5  # Assay SD (µm)
B3 = 1  # Target (µm)
B4 = 3  # Readings per strip
B5 = 2600  # Spending cap (CAD)
B6 = B1 ** 2 + 2 * B2 ** 2 / B4  # Recorded pair variance (µm²)
B7 = 1.96 ** 2 * B6 / B3 ** 2  # Continuous pair equivalent
B8 = 120 + 20 * B4  # Cost per pair (CAD)
B9 = B7 * B8  # Continuous budget (CAD)
B10 = B5 / B8  # Affordable pair equivalent
B11 = B5 - B9  # Continuous headroom (CAD)

print('Recorded pair variance (µm²) = ', format(B6, ".8g"), sep="")
print('Continuous pair equivalent = ', format(B7, ".8g"), sep="")
print('Cost per pair (CAD) = ', format(B8, ".8g"), sep="")
print('Continuous budget (CAD) = ', format(B9, ".8g"), sep="")
print('Affordable pair equivalent = ', format(B10, ".8g"), sep="")
print('Continuous headroom (CAD) = ', format(B11, ".8g"), sep="")
