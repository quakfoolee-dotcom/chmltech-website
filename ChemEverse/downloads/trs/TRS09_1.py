from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 12.0  # Measured rise (K)
B2 = 12.0  # Sample capacity (J/K)
B3 = 6.0  # Cell capacity (J/K)
B4 = B2 + B3  # Total capacity (J/K)
B5 = B4 / B2  # Inertia (1)
B6 = B3 * B1  # Cell uptake (J)
B7 = B2 * B1  # Sample uptake (J)
B8 = B6 + B7  # Release (J)
B9 = B8 / B2  # Equivalent rise (K)

print('Total capacity (J/K) = ', format(B4, ".8g"), sep="")
print('Inertia (1) = ', format(B5, ".8g"), sep="")
print('Cell uptake (J) = ', format(B6, ".8g"), sep="")
print('Sample uptake (J) = ', format(B7, ".8g"), sep="")
print('Release (J) = ', format(B8, ".8g"), sep="")
print('Equivalent rise (K) = ', format(B9, ".8g"), sep="")
