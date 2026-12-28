from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.0  # Net pressure (bar)
B2 = 60.0  # Permeance (L/(m² h bar))
B3 = 0.0005  # Deposition (m² h/(L min))
B4 = 0.02  # Removal (min⁻¹)
B5 = 25.0  # Area (m²)
B6 = B1 * B2  # Clean flux (L/(m² h))
B7 = B3 * B6  # Initial slope (1/min)
B8 = B7 / B4  # Rate ratio
B9 = (sqrt(1 + 4 * B8) - 1) / 2  # Steady resistance ratio
B10 = B6 / (1 + B9)  # Steady flux (L/(m² h))
B11 = B10 * B5 / 1000  # Production (m³/h)

print('Clean flux (L/(m² h)) = ', format(B6, ".8g"), sep="")
print('Initial slope (1/min) = ', format(B7, ".8g"), sep="")
print('Rate ratio = ', format(B8, ".8g"), sep="")
print('Steady resistance ratio = ', format(B9, ".8g"), sep="")
print('Steady flux (L/(m² h)) = ', format(B10, ".8g"), sep="")
print('Production (m³/h) = ', format(B11, ".8g"), sep="")
