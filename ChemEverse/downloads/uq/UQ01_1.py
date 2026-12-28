from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2  # Underlying pair SD (µm)
B2 = 1  # Assay SD (µm)
B3 = 8  # Pairs
B4 = 2  # Readings
B5 = 1  # Target half-width (µm)
B6 = B2 ** 2 / B4  # Assay variance per strip (µm²)
B7 = B1 ** 2 + 2 * B6  # Recorded pair variance (µm²)
B8 = 200 * B6 / B7  # Assay fraction (%)
B9 = sqrt(B7 / B3)  # Mean SE (µm)
B10 = 1.96 * B9  # 95% half-width (µm)
B11 = B3 * (B10 / B5) ** 2  # Required pair equivalent

print('Assay variance per strip (µm²) = ', format(B6, ".8g"), sep="")
print('Recorded pair variance (µm²) = ', format(B7, ".8g"), sep="")
print('Assay fraction (%) = ', format(B8, ".8g"), sep="")
print('Mean SE (µm) = ', format(B9, ".8g"), sep="")
print('95% half-width (µm) = ', format(B10, ".8g"), sep="")
print('Required pair equivalent = ', format(B11, ".8g"), sep="")
