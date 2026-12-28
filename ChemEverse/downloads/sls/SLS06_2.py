from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 100  # Pressure (kPa)
B2 = 1800  # Blank flux (L/(m² h))
B3 = 300  # Loaded flux (L/(m² h))
B4 = 10  # Thickness (mm)
B5 = B2 / 3600000  # Blank flux (m/s)
B6 = B3 / 3600000  # Loaded flux (m/s)
B7 = B1 * 1000000 / B5  # Support (m⁻¹)
B8 = B1 * 1000000 / B6  # Total (m⁻¹)
B9 = B8 - B7  # Cake (m⁻¹)
B10 = B4 * 100000000000 / B9  # Permeability (10⁻¹⁴ m²)

print('Blank flux (m/s) = ', format(B5, ".8g"), sep="")
print('Loaded flux (m/s) = ', format(B6, ".8g"), sep="")
print('Support (m⁻¹) = ', format(B7, ".8g"), sep="")
print('Total (m⁻¹) = ', format(B8, ".8g"), sep="")
print('Cake (m⁻¹) = ', format(B9, ".8g"), sep="")
print('Permeability (10⁻¹⁴ m²) = ', format(B10, ".8g"), sep="")
