from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 120  # Pressure (kPa)
B2 = 1.5  # Viscosity (mPa s)
B3 = 8  # Thickness (mm)
B4 = 2  # Permeability (10⁻¹⁴ m²)
B5 = 2  # Support (10¹¹ m⁻¹)
B6 = B3 / B4  # Cake (10¹¹ m⁻¹)
B7 = B5 + B6  # Total (10¹¹ m⁻¹)
B8 = B1 * B6 / B7  # Cake pressure (kPa)
B9 = B8 * 1000000 / B3  # Cake gradient (Pa/m)
B10 = B4 * B9 / (100000000000 * B2)  # Flux (m/s)
B11 = B10 * 3600000  # Flux (L/(m² h))

print('Cake (10¹¹ m⁻¹) = ', format(B6, ".8g"), sep="")
print('Total (10¹¹ m⁻¹) = ', format(B7, ".8g"), sep="")
print('Cake pressure (kPa) = ', format(B8, ".8g"), sep="")
print('Cake gradient (Pa/m) = ', format(B9, ".8g"), sep="")
print('Flux (m/s) = ', format(B10, ".8g"), sep="")
print('Flux (L/(m² h)) = ', format(B11, ".8g"), sep="")
