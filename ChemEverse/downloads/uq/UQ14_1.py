from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4  # Between variance ((g/L)²)
B2 = 0.25  # Within variance ((g/L)²)
B3 = 6  # Batches
B4 = 0.75  # SE budget (g/L)
B5 = sqrt(B1 / B3)  # Cluster SE (g/L)
B6 = B1 + B2  # Row variance ((g/L)²)
B7 = sqrt(B6 / (2 * B3))  # Row SE (g/L)
B8 = B7 / B5  # SE ratio
B9 = 100 * (1 - B8)  # Understatement (%)
B10 = B5 - B4  # Batch SE excess (g/L)

print('Cluster SE (g/L) = ', format(B5, ".8g"), sep="")
print('Row variance ((g/L)²) = ', format(B6, ".8g"), sep="")
print('Row SE (g/L) = ', format(B7, ".8g"), sep="")
print('SE ratio = ', format(B8, ".8g"), sep="")
print('Understatement (%) = ', format(B9, ".8g"), sep="")
print('Batch SE excess (g/L) = ', format(B10, ".8g"), sep="")
