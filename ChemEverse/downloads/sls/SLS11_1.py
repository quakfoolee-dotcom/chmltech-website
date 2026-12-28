from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 32.0  # Permeate (L/h)
B2 = 4.5  # Feed (g/L)
B3 = 0.5  # Permeate (g/L)
B4 = 2.0  # Area (m²)
B5 = 8.0  # Pressure (bar)
B6 = 3.0  # Feed osmotic pressure (bar)
B7 = B1 / B4  # Flux (L/(m² h))
B8 = 1 - B3 / B2  # Rejection
B9 = B5 - B6 * B8  # Net pressure (bar)
B10 = B7 / B9  # Water A (L/(m² h bar))
B11 = B7 * B3  # Salt flux (g/(m² h))
B12 = B11 / (B2 - B3)  # Salt B (L/(m² h))

print('Flux (L/(m² h)) = ', format(B7, ".8g"), sep="")
print('Rejection = ', format(B8, ".8g"), sep="")
print('Net pressure (bar) = ', format(B9, ".8g"), sep="")
print('Water A (L/(m² h bar)) = ', format(B10, ".8g"), sep="")
print('Salt flux (g/(m² h)) = ', format(B11, ".8g"), sep="")
print('Salt B (L/(m² h)) = ', format(B12, ".8g"), sep="")
