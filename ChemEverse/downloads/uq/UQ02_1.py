from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 79  # High speed, high air (points)
B2 = 67  # Low speed, high air (points)
B3 = 65  # High speed, low air (points)
B4 = 69  # Low speed, low air (points)
B5 = 0.25  # High-air share
B6 = B1 - B2  # High-air change (points)
B7 = B3 - B4  # Low-air change (points)
B8 = (B6 - B7) / 2  # Interaction effect (points)
B9 = B8 / 2  # Product coefficient (points)
B10 = (B6 + B7) / 2  # Equal-weight gain (points)
B11 = B5 * B6 + (1 - B5) * B7  # Production gain (points)

print('High-air change (points) = ', format(B6, ".8g"), sep="")
print('Low-air change (points) = ', format(B7, ".8g"), sep="")
print('Interaction effect (points) = ', format(B8, ".8g"), sep="")
print('Product coefficient (points) = ', format(B9, ".8g"), sep="")
print('Equal-weight gain (points) = ', format(B10, ".8g"), sep="")
print('Production gain (points) = ', format(B11, ".8g"), sep="")
