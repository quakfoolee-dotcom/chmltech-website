from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 9.0  # Scale ratio (–)
B2 = 0.155  # Exponent deviation (–)
B3 = 0.075  # Log intercept deviation (–)
B4 = 0.125  # Log discrepancy deviation (–)
B5 = log(B1)  # Log scale ratio (–)
B6 = (B2 * B5) ** 2  # Slope variance contribution (–)
B7 = B3 ** 2 + B4 ** 2  # Other variance (–)
B8 = sqrt(B6 + B7)  # Combined log deviation (–)
B9 = 100 * B6 / B8 ** 2  # Exponent share (%)
B10 = exp(1.959964 * B8)  # Upper 97.5% factor (–)

print('Log scale ratio (–) = ', format(B5, ".8g"), sep="")
print('Slope variance contribution (–) = ', format(B6, ".8g"), sep="")
print('Other variance (–) = ', format(B7, ".8g"), sep="")
print('Combined log deviation (–) = ', format(B8, ".8g"), sep="")
print('Exponent share (%) = ', format(B9, ".8g"), sep="")
print('Upper 97.5% factor (–) = ', format(B10, ".8g"), sep="")
