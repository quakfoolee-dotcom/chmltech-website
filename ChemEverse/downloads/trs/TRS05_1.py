from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.8  # Shape (1)
B2 = 2.0  # Bi (1)
B3 = exp(2 * B1)  # Exponential (1)
B4 = (B3 - 1) / (B3 + 1)  # Tanh (1)
B5 = (exp(B1) + exp(-B1)) / 2  # Cosh (1)
B6 = 2 * B1 * B4 / B2  # Surface (1)
B7 = B6 + 2 * log(B5)  # Centre (1)
B8 = 2 * B1 ** 2 * exp(-B7)  # Source δ (1)

print('Exponential (1) = ', format(B3, ".8g"), sep="")
print('Tanh (1) = ', format(B4, ".8g"), sep="")
print('Cosh (1) = ', format(B5, ".8g"), sep="")
print('Surface (1) = ', format(B6, ".8g"), sep="")
print('Centre (1) = ', format(B7, ".8g"), sep="")
print('Source δ (1) = ', format(B8, ".8g"), sep="")
