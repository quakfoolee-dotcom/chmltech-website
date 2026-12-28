from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 160.0  # High flux (L/(m² h))
B2 = 72.0  # Low flux (L/(m² h))
B3 = 4.0  # High pressure (bar)
B4 = 1.0  # Cloth R (10¹² m⁻¹)
B5 = 2.0  # Dry mass (kg/m²)
B6 = 360 * B3 / B1  # High total R (10¹² m⁻¹)
B7 = 360 / B2  # Low total R (10¹² m⁻¹)
B8 = (B6 - B4) / (B7 - B4)  # Cake ratio
B9 = log(B8) / log(B3)  # Exponent
B10 = (B7 - B4) / B5  # Reference α (10¹² m/kg)
B11 = B10 * 9 ** B9  # Predicted α (10¹² m/kg)

print('High total R (10¹² m⁻¹) = ', format(B6, ".8g"), sep="")
print('Low total R (10¹² m⁻¹) = ', format(B7, ".8g"), sep="")
print('Cake ratio = ', format(B8, ".8g"), sep="")
print('Exponent = ', format(B9, ".8g"), sep="")
print('Reference α (10¹² m/kg) = ', format(B10, ".8g"), sep="")
print('Predicted α (10¹² m/kg) = ', format(B11, ".8g"), sep="")
