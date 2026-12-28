from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.2  # Signal difference
B2 = 2  # Time (min)
B3 = 0.02  # Single SD
B4 = 0.95  # Rate ceiling (min⁻¹)
B5 = sqrt(2) * B3  # Difference SD
B6 = log(1 / B1) / B2  # Rate estimate (min⁻¹)
B7 = B5 / (B1 * B2)  # Rate SE (min⁻¹)
B8 = B6 + 1.96 * B7  # Wald upper (min⁻¹)
B9 = log(1 / (B1 - 1.96 * B5)) / B2  # Profile upper (min⁻¹)
B10 = B4 - B9  # Profile margin (min⁻¹)

print('Difference SD = ', format(B5, ".8g"), sep="")
print('Rate estimate (min⁻¹) = ', format(B6, ".8g"), sep="")
print('Rate SE (min⁻¹) = ', format(B7, ".8g"), sep="")
print('Wald upper (min⁻¹) = ', format(B8, ".8g"), sep="")
print('Profile upper (min⁻¹) = ', format(B9, ".8g"), sep="")
print('Profile margin (min⁻¹) = ', format(B10, ".8g"), sep="")
