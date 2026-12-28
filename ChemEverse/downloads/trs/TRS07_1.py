from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 60.0  # Heater step (W)
B2 = 60.0  # Time (s)
B3 = 60.0  # Response time (s)
B4 = 2.568482  # Measured rise (K)
B5 = 0.04  # Residual (K)
B6 = B1 / B4  # Apparent UA (W/K)
B7 = 1 - exp(-B2 / B3)  # Response fraction (1)
B8 = B4 - B5  # Net rise (K)
B9 = B8 / B7  # Asymptote (K)
B10 = B1 / B9  # Corrected UA (W/K)
B11 = B10 * B3  # Capacity (J/K)

print('Apparent UA (W/K) = ', format(B6, ".8g"), sep="")
print('Response fraction (1) = ', format(B7, ".8g"), sep="")
print('Net rise (K) = ', format(B8, ".8g"), sep="")
print('Asymptote (K) = ', format(B9, ".8g"), sep="")
print('Corrected UA (W/K) = ', format(B10, ".8g"), sep="")
print('Capacity (J/K) = ', format(B11, ".8g"), sep="")
