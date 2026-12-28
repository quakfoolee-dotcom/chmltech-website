from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1400  # Feed (kg/h)
B2 = 15  # Feed solids (%)
B3 = 45  # Bottom solids (%)
B4 = 3  # Top solids (%)
B5 = (B2 - B4) / (B3 - B4)  # Bottom fraction
B6 = B1 * B5  # Wet bottom (kg/h)
B7 = B1 - B6  # Wet top (kg/h)
B8 = B7 * B4 / 100  # Dry top (kg/h)
B9 = B1 * B2 / 100 - B8  # Dry bottom (kg/h)
B10 = B6 - B9  # Bottom water (kg/h)

print('Bottom fraction = ', format(B5, ".8g"), sep="")
print('Wet bottom (kg/h) = ', format(B6, ".8g"), sep="")
print('Wet top (kg/h) = ', format(B7, ".8g"), sep="")
print('Dry top (kg/h) = ', format(B8, ".8g"), sep="")
print('Dry bottom (kg/h) = ', format(B9, ".8g"), sep="")
print('Bottom water (kg/h) = ', format(B10, ".8g"), sep="")
