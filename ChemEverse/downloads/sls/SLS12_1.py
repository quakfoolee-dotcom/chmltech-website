from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 30.0  # Flux (L/(m² h))
B2 = 5.0  # Diffusivity (10⁻¹⁰ m²/s)
B3 = 60.0  # Thickness (μm)
B4 = 5.0  # Bulk (g/L)
B5 = 40.0  # Threshold (g/L)
B6 = 360 * B2 / B3  # Transfer (L/(m² h))
B7 = B1 / B6  # Exposure ratio
B8 = B4 * exp(B7 / 2)  # Midpoint (g/L)
B9 = B4 * exp(B7)  # Wall (g/L)
B10 = B6 * log(B5 / B4)  # Limit (L/(m² h))
B11 = B10 - B1  # Margin (L/(m² h))

print('Transfer (L/(m² h)) = ', format(B6, ".8g"), sep="")
print('Exposure ratio = ', format(B7, ".8g"), sep="")
print('Midpoint (g/L) = ', format(B8, ".8g"), sep="")
print('Wall (g/L) = ', format(B9, ".8g"), sep="")
print('Limit (L/(m² h)) = ', format(B10, ".8g"), sep="")
print('Margin (L/(m² h)) = ', format(B11, ".8g"), sep="")
