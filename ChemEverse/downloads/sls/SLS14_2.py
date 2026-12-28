from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 50.0  # Fouled flux (L/(m² h))
B2 = 90.0  # Rinsed flux (L/(m² h))
B3 = 120.0  # Clean flux (L/(m² h))
B4 = B3 / B1  # Total ratio before
B5 = B3 / B2  # Total ratio after
B6 = B4 - 1  # Added ratio before
B7 = B5 - 1  # Added ratio after
B8 = B6 - B7  # Removed ratio
B9 = 100 * B8 / B6  # Removal (%)

print('Total ratio before = ', format(B4, ".8g"), sep="")
print('Total ratio after = ', format(B5, ".8g"), sep="")
print('Added ratio before = ', format(B6, ".8g"), sep="")
print('Added ratio after = ', format(B7, ".8g"), sep="")
print('Removed ratio = ', format(B8, ".8g"), sep="")
print('Removal (%) = ', format(B9, ".8g"), sep="")
