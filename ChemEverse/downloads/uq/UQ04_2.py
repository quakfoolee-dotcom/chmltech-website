from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1.5  # Run SD (pp)
B2 = 4  # Centre runs
B3 = 84  # Fitted mean (%)
B4 = 81  # Specification (%)
B5 = B1 ** 2 / B2  # Mean variance (pp²)
B6 = 1.96 * sqrt(B5)  # Mean half-width (pp)
B7 = B5 + B1 ** 2  # Prediction variance (pp²)
B8 = 1.96 * sqrt(B7)  # Prediction half-width (pp)
B9 = B3 - B8  # Lower prediction endpoint (%)
B10 = B9 - B4  # Specification margin (pp)

print('Mean variance (pp²) = ', format(B5, ".8g"), sep="")
print('Mean half-width (pp) = ', format(B6, ".8g"), sep="")
print('Prediction variance (pp²) = ', format(B7, ".8g"), sep="")
print('Prediction half-width (pp) = ', format(B8, ".8g"), sep="")
print('Lower prediction endpoint (%) = ', format(B9, ".8g"), sep="")
print('Specification margin (pp) = ', format(B10, ".8g"), sep="")
