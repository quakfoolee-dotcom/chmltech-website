from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.3  # Release (1/DV)
B2 = 0.6  # Uptake (1/DV)
B3 = 0.9  # Clearance (1/DV)
B4 = B1 + B2 + B3  # Rate sum (1/DV)
B5 = B1 * B3  # Rate product (1/DV²)
B6 = sqrt(B4 ** 2 - 4 * B5)  # Root spacing (1/DV)
B7 = (B4 + B6) / 2  # Fast rate (1/DV)
B8 = B5 / B7  # Slow rate (1/DV)
B9 = log(2) / B8  # Tail half-dose (DV)

print('Rate sum (1/DV) = ', format(B4, ".8g"), sep="")
print('Rate product (1/DV²) = ', format(B5, ".8g"), sep="")
print('Root spacing (1/DV) = ', format(B6, ".8g"), sep="")
print('Fast rate (1/DV) = ', format(B7, ".8g"), sep="")
print('Slow rate (1/DV) = ', format(B8, ".8g"), sep="")
print('Tail half-dose (DV) = ', format(B9, ".8g"), sep="")
