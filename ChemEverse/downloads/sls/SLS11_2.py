from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.25  # Permeate limit (g/L)
B2 = 5.0  # Feed (g/L)
B3 = 2.0  # Salt B (L/(m² h))
B4 = 3.0  # Water A (L/(m² h bar))
B5 = 3.0  # Osmotic pressure (bar)
B6 = 20.0  # Area (m²)
B7 = B1 / B2  # Passage
B8 = 1 - B7  # Rejection
B9 = B3 * B8 / B7  # Flux (L/(m² h))
B10 = B9 / B4 + B5 * B8  # Pressure (bar)
B11 = B9 * B6  # Permeate (L/h)
B12 = B11 * B1  # Salt load (g/h)

print('Passage = ', format(B7, ".8g"), sep="")
print('Rejection = ', format(B8, ".8g"), sep="")
print('Flux (L/(m² h)) = ', format(B9, ".8g"), sep="")
print('Pressure (bar) = ', format(B10, ".8g"), sep="")
print('Permeate (L/h) = ', format(B11, ".8g"), sep="")
print('Salt load (g/h) = ', format(B12, ".8g"), sep="")
