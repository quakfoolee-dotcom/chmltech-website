from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5.0  # Forecast (DV)
B2 = 0.05  # Log SD (1)
B3 = 0.672666667  # Clearance (1/DV)
B4 = -0.042444444  # Offset (1)
B5 = B1 - 2  # Centered dose (DV)
B6 = 1 / 9 + B5 ** 2 / 15  # Leverage (1)
B7 = B2 * sqrt(1 + B6)  # Prediction SD (1)
B8 = B4 - B3 * B1  # Log median (1)
B9 = B8 + 1.96 * B7  # Upper log endpoint (1)
B10 = 100 * exp(B9)  # Upper residue (%)

print('Centered dose (DV) = ', format(B5, ".8g"), sep="")
print('Leverage (1) = ', format(B6, ".8g"), sep="")
print('Prediction SD (1) = ', format(B7, ".8g"), sep="")
print('Log median (1) = ', format(B8, ".8g"), sep="")
print('Upper log endpoint (1) = ', format(B9, ".8g"), sep="")
print('Upper residue (%) = ', format(B10, ".8g"), sep="")
