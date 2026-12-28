from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1.0  # Velocity (m/s)
B2 = 1.0  # Radius (μm)
B3 = 0.5  # Gap (mm)
B4 = 0.2  # Background D (μm²/s)
B5 = 0.08  # Bulk fraction
B6 = 6000 * B1 / B3  # Shear rate (s⁻¹)
B7 = 0.003 * B2 ** 2 * B6  # Migration D (μm²/s)
B8 = B4 + B7  # Total D (μm²/s)
B9 = 3.6 * (2 * B8 ** 2 * B6 / 1000000) ** (1 / 3)  # Transfer (L/(m² h))
B10 = log(0.45 / B5)  # Log concentration ratio
B11 = B9 * B10  # Threshold flux (L/(m² h))

print('Shear rate (s⁻¹) = ', format(B6, ".8g"), sep="")
print('Migration D (μm²/s) = ', format(B7, ".8g"), sep="")
print('Total D (μm²/s) = ', format(B8, ".8g"), sep="")
print('Transfer (L/(m² h)) = ', format(B9, ".8g"), sep="")
print('Log concentration ratio = ', format(B10, ".8g"), sep="")
print('Threshold flux (L/(m² h)) = ', format(B11, ".8g"), sep="")
