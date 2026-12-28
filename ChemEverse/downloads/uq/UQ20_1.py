from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1.9  # First reading (K)
B2 = 3.6  # Second reading (K)
B3 = 0.1  # Loss rate (min⁻¹)
B4 = 0.7  # Power fraction
B5 = 10  # Target (K)
B6 = (1 - exp(-B3)) / B3  # First basis (min)
B7 = (1 - exp(-2 * B3)) / B3  # Second basis (min)
B8 = (B1 * B6 + B2 * B7) / (B6 ** 2 + B7 ** 2)  # Slope (K/min)
B9 = B4 * (1 - exp(-12 * B3)) / B3  # Transfer basis (min)
B10 = B8 * B9  # Rise (K)
B11 = B5 - B10  # Target shortfall (K)

print('First basis (min) = ', format(B6, ".8g"), sep="")
print('Second basis (min) = ', format(B7, ".8g"), sep="")
print('Slope (K/min) = ', format(B8, ".8g"), sep="")
print('Transfer basis (min) = ', format(B9, ".8g"), sep="")
print('Rise (K) = ', format(B10, ".8g"), sep="")
print('Target shortfall (K) = ', format(B11, ".8g"), sep="")
