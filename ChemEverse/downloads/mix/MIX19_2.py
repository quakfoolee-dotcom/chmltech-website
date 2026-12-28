from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.9  # Diameter ratio (–)
B2 = 0.94  # Speed exponent (–)
B3 = 5.6  # Pilot speed (1/s)
B4 = 0.215  # Pilot diameter (m)
B5 = B1 ** (-B2)  # Speed ratio (–)
B6 = B5 * B3  # Large speed (1/s)
B7 = B4 * B1  # Large diameter (m)
B8 = pi * B6 * B7  # Tip speed (m/s)
B9 = B5 ** 3 * B1 ** 2  # Power density ratio (–)
B10 = 0.6 * B6 * B7 ** 3  # Large discharge (m³/s)

print('Speed ratio (–) = ', format(B5, ".8g"), sep="")
print('Large speed (1/s) = ', format(B6, ".8g"), sep="")
print('Large diameter (m) = ', format(B7, ".8g"), sep="")
print('Tip speed (m/s) = ', format(B8, ".8g"), sep="")
print('Power density ratio (–) = ', format(B9, ".8g"), sep="")
print('Large discharge (m³/s) = ', format(B10, ".8g"), sep="")
