from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5.0  # Diameter ratio (–)
B2 = 0.64  # Weight on power density (–)
B3 = 230.0  # Pilot speed (rpm)
B4 = 0.33  # Pilot impeller (m)
B5 = 6 * B2 / (1 + 8 * B2)  # Optimal exponent (–)
B6 = B1 ** (-B5)  # Speed ratio (–)
B7 = 1 / B6  # Turnover time ratio (–)
B8 = B1 ** 2 * B6 ** 3  # Power density ratio (–)
B9 = B3 * B6  # New shaft speed (rpm)
B10 = pi * B4 * B1 * B9 / 60  # Tip speed (m/s)

print('Optimal exponent (–) = ', format(B5, ".8g"), sep="")
print('Speed ratio (–) = ', format(B6, ".8g"), sep="")
print('Turnover time ratio (–) = ', format(B7, ".8g"), sep="")
print('Power density ratio (–) = ', format(B8, ".8g"), sep="")
print('New shaft speed (rpm) = ', format(B9, ".8g"), sep="")
print('Tip speed (m/s) = ', format(B10, ".8g"), sep="")
