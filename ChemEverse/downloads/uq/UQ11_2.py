from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1  # Candidate (min⁻¹)
B2 = 2  # Time (min)
B3 = 0.2  # Observed difference
B4 = 0.03  # Difference SD
B5 = 1.96  # Normal multiplier
B6 = exp(-B1 * B2)  # Expected difference
B7 = B3 - B6  # Raw discrepancy
B8 = B7 / 2  # Background shift
B9 = (B7 / B4) ** 2  # Profile statistic
B10 = B5 ** 2  # Likelihood cutoff
B11 = B10 - B9  # Acceptance margin

print('Expected difference = ', format(B6, ".8g"), sep="")
print('Raw discrepancy = ', format(B7, ".8g"), sep="")
print('Background shift = ', format(B8, ".8g"), sep="")
print('Profile statistic = ', format(B9, ".8g"), sep="")
print('Likelihood cutoff = ', format(B10, ".8g"), sep="")
print('Acceptance margin = ', format(B11, ".8g"), sep="")
