from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 44.0  # Larger pilot time (s)
B2 = 20.8  # Smaller pilot time (s)
B3 = 2.15  # Pilot length ratio (–)
B4 = 6.3  # Holdout length ratio (–)
B5 = B1 / B2  # Time ratio (–)
B6 = log(B3)  # Log length separation (–)
B7 = log(B5) / B6  # Fitted exponent (–)
B8 = log(B4) / B6  # Extrapolation factor (–)
B9 = B2 * B4 ** B7  # Predicted time (s)
B10 = B9 / 110  # Predicted to observed ratio (–)

print('Time ratio (–) = ', format(B5, ".8g"), sep="")
print('Log length separation (–) = ', format(B6, ".8g"), sep="")
print('Fitted exponent (–) = ', format(B7, ".8g"), sep="")
print('Extrapolation factor (–) = ', format(B8, ".8g"), sep="")
print('Predicted time (s) = ', format(B9, ".8g"), sep="")
print('Predicted to observed ratio (–) = ', format(B10, ".8g"), sep="")
