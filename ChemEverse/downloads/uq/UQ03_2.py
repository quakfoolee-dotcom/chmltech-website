from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2  # Run SD (flux)
B2 = 1.5  # Partner magnitude (flux)
B3 = 16  # Runs
B4 = 1.25  # Allowable RMSE (flux)
B5 = 2 * B1 / sqrt(B3)  # Single-sign SE (flux)
B6 = B5 ** 2 + B2 ** 2  # Single-sign MSE (flux²)
B7 = sqrt(B6)  # Single-sign RMSE (flux)
B8 = 100 * B2 ** 2 / B6  # Bias share (%)
B9 = 2 * B1 / sqrt(B3)  # Complementary RMSE (flux)
B10 = B4 - B9  # Complementary clearance (flux)

print('Single-sign SE (flux) = ', format(B5, ".8g"), sep="")
print('Single-sign MSE (flux²) = ', format(B6, ".8g"), sep="")
print('Single-sign RMSE (flux) = ', format(B7, ".8g"), sep="")
print('Bias share (%) = ', format(B8, ".8g"), sep="")
print('Complementary RMSE (flux) = ', format(B9, ".8g"), sep="")
print('Complementary clearance (flux) = ', format(B10, ".8g"), sep="")
