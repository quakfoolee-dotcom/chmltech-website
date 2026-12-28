from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 200.0  # Wash volume (L)
B2 = 100.0  # Holdup (L)
B3 = 0.2  # Slow fraction
B4 = 0.2  # Slow turnover
B5 = 10.0  # Chloride (g/L)
B6 = B1 / B2  # Wash ratio
B7 = (1 - B3 * B4) / (1 - B3)  # Fast turnover
B8 = exp(-B7 * B6)  # Fast ratio
B9 = exp(-B4 * B6)  # Slow ratio
B10 = (1 - B3) * B8 + B3 * B9  # Residual fraction
B11 = B10 * B5 * B2  # Residual mass (g)

print('Wash ratio = ', format(B6, ".8g"), sep="")
print('Fast turnover = ', format(B7, ".8g"), sep="")
print('Fast ratio = ', format(B8, ".8g"), sep="")
print('Slow ratio = ', format(B9, ".8g"), sep="")
print('Residual fraction = ', format(B10, ".8g"), sep="")
print('Residual mass (g) = ', format(B11, ".8g"), sep="")
