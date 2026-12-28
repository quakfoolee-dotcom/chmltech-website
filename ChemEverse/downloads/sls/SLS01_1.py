from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1000  # Feed (kg/h)
B2 = 15  # Feed solids (%)
B3 = 90  # Capture (%)
B4 = 20  # Water split (%)
B5 = B1 * B2 / 100  # Dry feed (kg/h)
B6 = B1 - B5  # Water feed (kg/h)
B7 = B5 * B3 / 100  # Dry bottom (kg/h)
B8 = B7 + B6 * B4 / 100  # Wet bottom (kg/h)
B9 = B5 - B7  # Dry loss (kg/h)
B10 = 100 * B9 / (B1 - B8)  # Top solids (%)

print('Dry feed (kg/h) = ', format(B5, ".8g"), sep="")
print('Water feed (kg/h) = ', format(B6, ".8g"), sep="")
print('Dry bottom (kg/h) = ', format(B7, ".8g"), sep="")
print('Wet bottom (kg/h) = ', format(B8, ".8g"), sep="")
print('Dry loss (kg/h) = ', format(B9, ".8g"), sep="")
print('Top solids (%) = ', format(B10, ".8g"), sep="")
