from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 130.0  # Initial drop diameter (µm)
B2 = 0.064  # Evaporation coefficient (mm²/s)
B3 = 1.15  # Mean axial speed (m/s)
B4 = 3.3  # Useful height (m)
B5 = B1 / 1000  # Diameter (mm)
B6 = B5 ** 2 / B2  # Ideal lifetime (s)
B7 = B4 / B3  # Nominal flight time (s)
B8 = B3 * B6  # Required flight distance (m)
B9 = 1000 * sqrt(B2 * B7)  # Largest ideal drop (µm)
B10 = B6 / B7  # Lifetime to flight ratio (–)

print('Diameter (mm) = ', format(B5, ".8g"), sep="")
print('Ideal lifetime (s) = ', format(B6, ".8g"), sep="")
print('Nominal flight time (s) = ', format(B7, ".8g"), sep="")
print('Required flight distance (m) = ', format(B8, ".8g"), sep="")
print('Largest ideal drop (µm) = ', format(B9, ".8g"), sep="")
print('Lifetime to flight ratio (–) = ', format(B10, ".8g"), sep="")
