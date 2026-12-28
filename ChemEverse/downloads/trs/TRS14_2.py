from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20.0  # Elapsed (s)
B2 = 4.0  # Initial contrast (K)
B3 = 1.0  # Later contrast (K)
B4 = 100.0  # Capacity (kJ/K)
B5 = 0.2  # Local share (1)
B6 = log(B2 / B3)  # Log decrement (1)
B7 = B1 / B6  # Exchange time (s)
B8 = B4 * B5  # Local capacity (kJ/K)
B9 = B8 * (1 - B5)  # Reduced capacity (kJ/K)
B10 = B9 / B7  # Exchange (kW/K)
B11 = B10 * B2  # Initial transfer (kW)

print('Log decrement (1) = ', format(B6, ".8g"), sep="")
print('Exchange time (s) = ', format(B7, ".8g"), sep="")
print('Local capacity (kJ/K) = ', format(B8, ".8g"), sep="")
print('Reduced capacity (kJ/K) = ', format(B9, ".8g"), sep="")
print('Exchange (kW/K) = ', format(B10, ".8g"), sep="")
print('Initial transfer (kW) = ', format(B11, ".8g"), sep="")
