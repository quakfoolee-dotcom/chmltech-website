from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.9  # Absolute correlation
B2 = 200  # Sweeps per chain
B3 = 4  # Chains
B4 = 0.1  # Target MCSE (SD)
B5 = B1 ** 2  # Memory
B6 = (1 + B5) / (1 - B5)  # Inflation
B7 = B3 * B2 / B6  # Effective count
B8 = 1 / sqrt(B7)  # Current MCSE (SD)
B9 = 1 / B4 ** 2  # Required effective count
B10 = B9 * B6 / B3  # Unrounded sweeps per chain

print('Memory = ', format(B5, ".8g"), sep="")
print('Inflation = ', format(B6, ".8g"), sep="")
print('Effective count = ', format(B7, ".8g"), sep="")
print('Current MCSE (SD) = ', format(B8, ".8g"), sep="")
print('Required effective count = ', format(B9, ".8g"), sep="")
print('Unrounded sweeps per chain = ', format(B10, ".8g"), sep="")
