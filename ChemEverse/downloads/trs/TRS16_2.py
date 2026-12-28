from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1  # Feedback
B2 = 1  # Cubic coefficient
B3 = 0.3  # Trial bias
B4 = B1 / (3 * B2)  # Squared turn
B5 = -sqrt(B4)  # Cold fold coordinate
B6 = B2 * B5 ** 3  # Cubic contribution
B7 = B6 - B1 * B5  # Upper bias
B8 = B7 - B3  # Signed distance
B9 = 2 * B7  # Full width

print('Squared turn = ', format(B4, ".8g"), sep="")
print('Cold fold coordinate = ', format(B5, ".8g"), sep="")
print('Cubic contribution = ', format(B6, ".8g"), sep="")
print('Upper bias = ', format(B7, ".8g"), sep="")
print('Signed distance = ', format(B8, ".8g"), sep="")
print('Full width = ', format(B9, ".8g"), sep="")
