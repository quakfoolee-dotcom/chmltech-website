from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3.0  # Bubble diameter (mm)
B2 = 10.0  # Gas holdup (%)
B3 = 0.3  # Liquid coefficient (mm/s)
B4 = 25.0  # Contact time (s)
B5 = B2 / 100  # Gas fraction (–)
B6 = 6000 * B5 / B1  # Area per mixture (m²/m³)
B7 = B6 / (1 - B5)  # Area per liquid (m²/m³)
B8 = B3 * B7 / 1000  # Transfer constant (1/s)
B9 = 1 / B8  # Transfer time (s)
B10 = 100 * (1 - exp(-B8 * B4))  # Gap closed (%)

print('Gas fraction (–) = ', format(B5, ".8g"), sep="")
print('Area per mixture (m²/m³) = ', format(B6, ".8g"), sep="")
print('Area per liquid (m²/m³) = ', format(B7, ".8g"), sep="")
print('Transfer constant (1/s) = ', format(B8, ".8g"), sep="")
print('Transfer time (s) = ', format(B9, ".8g"), sep="")
print('Gap closed (%) = ', format(B10, ".8g"), sep="")
