from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.04  # Decay constant (1/s)
B2 = 12.0  # Elapsed time (s)
B3 = 0.4  # Mean fraction (–)
B4 = 0.6  # Initial intensity (–)
B5 = B3 * (1 - B3)  # Binary variance (–)
B6 = B4 * B5  # Initial variance (–)
B7 = exp(-2 * B1 * B2)  # Retained variance (–)
B8 = B6 * B7  # Remaining variance (–)
B9 = B8 / B5  # Segregation intensity (–)
B10 = 100 * sqrt(B8) / B3  # Relative scatter (%)

print('Binary variance (–) = ', format(B5, ".8g"), sep="")
print('Initial variance (–) = ', format(B6, ".8g"), sep="")
print('Retained variance (–) = ', format(B7, ".8g"), sep="")
print('Remaining variance (–) = ', format(B8, ".8g"), sep="")
print('Segregation intensity (–) = ', format(B9, ".8g"), sep="")
print('Relative scatter (%) = ', format(B10, ".8g"), sep="")
