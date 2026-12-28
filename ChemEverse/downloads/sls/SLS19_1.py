from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5.0  # Feed (m³/h)
B2 = 4.0  # Dose (DV)
B3 = 51.0  # Flux (L/(m² h))
B4 = 40.0  # Module (m²)
B5 = B1 * B2  # Water (m³/h)
B6 = 1000 * B5  # Duty (L/h)
B7 = B6 / B3  # Area (m²)
B8 = B7 / B4  # Equivalent modules (1)
B9 = 10 * B4 * B3  # Installed flow (L/h)
B10 = 100 * (B9 / B6 - 1)  # Capacity margin (%)

print('Water (m³/h) = ', format(B5, ".8g"), sep="")
print('Duty (L/h) = ', format(B6, ".8g"), sep="")
print('Area (m²) = ', format(B7, ".8g"), sep="")
print('Equivalent modules (1) = ', format(B8, ".8g"), sep="")
print('Installed flow (L/h) = ', format(B9, ".8g"), sep="")
print('Capacity margin (%) = ', format(B10, ".8g"), sep="")
