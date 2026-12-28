from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 100  # Inlet (mg/L)
B2 = 0.5  # Rate (min⁻¹)
B3 = 1  # Bias allowance (mg/L)
B4 = B1 * exp(-2 * B2)  # Short exit (mg/L)
B5 = B1 * exp(-6 * B2)  # Long exit (mg/L)
B6 = (B4 - B5) / (4 * B2)  # Integrated mean (mg/L)
B7 = B1 * exp(-4 * B2)  # Midpoint (mg/L)
B8 = abs(B6 - B7)  # Bias magnitude (mg/L)
B9 = B8 - B3  # Excess bias (mg/L)

print('Short exit (mg/L) = ', format(B4, ".8g"), sep="")
print('Long exit (mg/L) = ', format(B5, ".8g"), sep="")
print('Integrated mean (mg/L) = ', format(B6, ".8g"), sep="")
print('Midpoint (mg/L) = ', format(B7, ".8g"), sep="")
print('Bias magnitude (mg/L) = ', format(B8, ".8g"), sep="")
print('Excess bias (mg/L) = ', format(B9, ".8g"), sep="")
