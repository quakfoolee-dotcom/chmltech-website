from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.18  # Mean SE (K)
B2 = 0.2  # Reading SD (K)
B3 = 9.8  # Forecast (K)
B4 = 9.1  # Observation (K)
B5 = 1.96  # Normal multiplier
B6 = B1 ** 2 + B2 ** 2  # Prediction variance (K²)
B7 = sqrt(B6)  # Prediction SD (K)
B8 = B4 - B3  # Residual (K)
B9 = abs(B8) / B7  # Standardized magnitude
B10 = B5 * B7  # Half-width (K)
B11 = max(0, abs(B8) - B10)  # Outside distance (K)

print('Prediction variance (K²) = ', format(B6, ".8g"), sep="")
print('Prediction SD (K) = ', format(B7, ".8g"), sep="")
print('Residual (K) = ', format(B8, ".8g"), sep="")
print('Standardized magnitude = ', format(B9, ".8g"), sep="")
print('Half-width (K) = ', format(B10, ".8g"), sep="")
print('Outside distance (K) = ', format(B11, ".8g"), sep="")
