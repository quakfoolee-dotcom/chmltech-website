from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 6.0  # Rise (K)
B2 = 120.0  # Capacity (kJ/K)
B3 = 6.0  # Conductance (kJ/(min K))
B4 = 20.0  # Time (min)
B5 = B2 / B3  # Time constant (min)
B6 = 1 - exp(-B4 / B5)  # Response fraction (1)
B7 = B1 / B6  # Asymptotic rise (K)
B8 = B3 * B7  # Release (kJ/min)
B9 = B8 * B4  # Total release (kJ)
B10 = B9 - B1 * B2  # Jacket heat (kJ)

print('Time constant (min) = ', format(B5, ".8g"), sep="")
print('Response fraction (1) = ', format(B6, ".8g"), sep="")
print('Asymptotic rise (K) = ', format(B7, ".8g"), sep="")
print('Release (kJ/min) = ', format(B8, ".8g"), sep="")
print('Total release (kJ) = ', format(B9, ".8g"), sep="")
print('Jacket heat (kJ) = ', format(B10, ".8g"), sep="")
