from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.0  # Pressure (bar)
B2 = 2.0  # Dry mass (kg/m²)
B3 = 2.0  # Reference α (10¹² m/kg)
B4 = 0.5  # Exponent
B5 = 1.0  # Cloth R (10¹² m⁻¹)
B6 = 12.0  # Area (m²)
B7 = B3 * B1 ** B4  # Operating α (10¹² m/kg)
B8 = B7 * B2  # Cake R (10¹² m⁻¹)
B9 = B8 + B5  # Total R (10¹² m⁻¹)
B10 = 360 * B1 / B9  # Flux (L/(m² h))
B11 = B1 * B8 / B9  # Cake loss (bar)
B12 = B10 * B6 / 1000  # Throughput (m³/h)

print('Operating α (10¹² m/kg) = ', format(B7, ".8g"), sep="")
print('Cake R (10¹² m⁻¹) = ', format(B8, ".8g"), sep="")
print('Total R (10¹² m⁻¹) = ', format(B9, ".8g"), sep="")
print('Flux (L/(m² h)) = ', format(B10, ".8g"), sep="")
print('Cake loss (bar) = ', format(B11, ".8g"), sep="")
print('Throughput (m³/h) = ', format(B12, ".8g"), sep="")
