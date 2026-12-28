from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4  # Linear coefficient (pp)
B2 = 4  # Curvature magnitude (pp)
B3 = 2  # Product coefficient (pp)
B4 = 0.5  # Pressure code
B5 = 1.2  # Required gain (pp)
B6 = B1 + B3 * B4  # Conditional slope (pp)
B7 = B6 / (2 * B2)  # Stationary flow code
B8 = min(1, max(-1, B7))  # Feasible flow code
B9 = 82 + 2 * B4 - 3 * B4 ** 2  # Baseline recovery (%)
B10 = B9 + B6 * B8 - B2 * B8 ** 2  # Predicted recovery (%)
B11 = B10 - B9 - B5  # Gain above requirement (pp)

print('Conditional slope (pp) = ', format(B6, ".8g"), sep="")
print('Stationary flow code = ', format(B7, ".8g"), sep="")
print('Feasible flow code = ', format(B8, ".8g"), sep="")
print('Baseline recovery (%) = ', format(B9, ".8g"), sep="")
print('Predicted recovery (%) = ', format(B10, ".8g"), sep="")
print('Gain above requirement (pp) = ', format(B11, ".8g"), sep="")
