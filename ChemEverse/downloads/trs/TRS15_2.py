from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.0  # Film drop (K)
B2 = 0.08  # Radius (m)
B3 = 9.0  # Source (kW/m³)
B4 = 6.0  # Interior drop (K)
B5 = B3 * 1000  # Source (W/m³)
B6 = B5 * B2 / 3  # Surface flux (W/m²)
B7 = B6 / B1  # Film coefficient (W/(m² K))
B8 = B4 / B2  # Mean radial gradient magnitude (K/m)
B9 = B6 / (2 * B8)  # Conductivity (W/(m K))
B10 = B7 * B2 / B9  # Biot number (1)

print('Source (W/m³) = ', format(B5, ".8g"), sep="")
print('Surface flux (W/m²) = ', format(B6, ".8g"), sep="")
print('Film coefficient (W/(m² K)) = ', format(B7, ".8g"), sep="")
print('Mean radial gradient magnitude (K/m) = ', format(B8, ".8g"), sep="")
print('Conductivity (W/(m K)) = ', format(B9, ".8g"), sep="")
print('Biot number (1) = ', format(B10, ".8g"), sep="")
