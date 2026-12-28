from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 30.0  # Bulk solids (g/L)
B2 = 150.0  # Wall solids (g/L)
B3 = 15.0  # Transfer (L/(m² h))
B4 = 1.5  # Pressure (bar)
B5 = 20.0  # Area (m²)
B6 = B2 / B1  # Enrichment (1)
B7 = B3 * log(B6)  # Film limit (L/(m² h))
B8 = 40 * B4  # Clean flux (L/(m² h))
B9 = 1 / (1 / B7 + 1 / B8)  # Blended flux (L/(m² h))
B10 = B9 * B5  # Flow (L/h)
B11 = B10 - 400  # Margin (L/h)

print('Enrichment (1) = ', format(B6, ".8g"), sep="")
print('Film limit (L/(m² h)) = ', format(B7, ".8g"), sep="")
print('Clean flux (L/(m² h)) = ', format(B8, ".8g"), sep="")
print('Blended flux (L/(m² h)) = ', format(B9, ".8g"), sep="")
print('Flow (L/h) = ', format(B10, ".8g"), sep="")
print('Margin (L/h) = ', format(B11, ".8g"), sep="")
