from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20.0  # Warming (K)
B2 = 300.0  # Reference T (K)
B3 = 60.0  # Activation (kJ/mol)
B4 = 0.02  # Reference k (1/min)
B5 = 10.0  # Time (min)
B6 = B2 + B1  # Hold T (K)
B7 = 1000 * B3 / 8.314  # Thermal parameter (K)
B8 = B7 * B1 / (B2 * B6)  # Log multiplier (1)
B9 = exp(B8)  # Multiplier (1)
B10 = B4 * B9  # Hold k (1/min)
B11 = 100 * (1 - exp(-B10 * B5))  # Conversion (%)

print('Hold T (K) = ', format(B6, ".8g"), sep="")
print('Thermal parameter (K) = ', format(B7, ".8g"), sep="")
print('Log multiplier (1) = ', format(B8, ".8g"), sep="")
print('Multiplier (1) = ', format(B9, ".8g"), sep="")
print('Hold k (1/min) = ', format(B10, ".8g"), sep="")
print('Conversion (%) = ', format(B11, ".8g"), sep="")
