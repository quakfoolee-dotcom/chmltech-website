from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 90.0  # Release (kJ/min)
B2 = 100.0  # Initial capacity (kJ/K)
B3 = 5.0  # Inflow (kJ/(min K))
B4 = 5.0  # Conductance (kJ/(min K))
B5 = 20.0  # Time (min)
B6 = B2 + B3 * B5  # Capacity (kJ/K)
B7 = log(B6 / B2) / B3  # Integrated inverse capacity (min K/kJ)
B8 = B3 + B4  # Coefficient (kJ/(min K))
B9 = B1 / B8 * (1 - exp(-B8 * B7))  # Rise (K)
B10 = B6 * B9  # Stored (kJ)
B11 = B1 * B5 - B10  # Jacket heat (kJ)

print('Capacity (kJ/K) = ', format(B6, ".8g"), sep="")
print('Integrated inverse capacity (min K/kJ) = ', format(B7, ".8g"), sep="")
print('Coefficient (kJ/(min K)) = ', format(B8, ".8g"), sep="")
print('Rise (K) = ', format(B9, ".8g"), sep="")
print('Stored (kJ) = ', format(B10, ".8g"), sep="")
print('Jacket heat (kJ) = ', format(B11, ".8g"), sep="")
