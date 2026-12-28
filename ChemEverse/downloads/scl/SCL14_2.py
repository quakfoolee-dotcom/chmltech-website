from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.38  # Half-span in log scale (–)
B2 = 0.128  # Log response noise (–)
B3 = 8.0  # Pairs of endpoint runs (–)
B4 = 2.15  # Prediction log distance (–)
B5 = 2 * B3  # Total runs (–)
B6 = B5 * B1 ** 2  # Design spread (–)
B7 = B6 / B2 ** 2  # Slope information (–)
B8 = 1 / sqrt(B7)  # Slope standard error (–)
B9 = B2 / sqrt(B5)  # Intercept standard error (–)
B10 = sqrt(B9 ** 2 + (B4 * B8) ** 2)  # Fitted mean error (log units)

print('Total runs (–) = ', format(B5, ".8g"), sep="")
print('Design spread (–) = ', format(B6, ".8g"), sep="")
print('Slope information (–) = ', format(B7, ".8g"), sep="")
print('Slope standard error (–) = ', format(B8, ".8g"), sep="")
print('Intercept standard error (–) = ', format(B9, ".8g"), sep="")
print('Fitted mean error (log units) = ', format(B10, ".8g"), sep="")
