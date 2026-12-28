from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3.8  # Prototype to model length ratio (–)
B2 = 1.55  # Model speed (m/s)
B3 = 0.425  # Model depth (m)
B4 = 12.5  # Kinematic viscosity (mm²/s)
B5 = B1 * B3  # Prototype depth (m)
B6 = B2 * sqrt(B1)  # Prototype speed (m/s)
B7 = B6 ** 2 / (9.81 * B5)  # Squared Froude group (–)
B8 = 1000000 * B2 * B3 / B4  # Model Reynolds number (–)
B9 = B1 ** 1.5  # Reynolds ratio (–)
B10 = B8 * B9  # Prototype Reynolds number (–)

print('Prototype depth (m) = ', format(B5, ".8g"), sep="")
print('Prototype speed (m/s) = ', format(B6, ".8g"), sep="")
print('Squared Froude group (–) = ', format(B7, ".8g"), sep="")
print('Model Reynolds number (–) = ', format(B8, ".8g"), sep="")
print('Reynolds ratio (–) = ', format(B9, ".8g"), sep="")
print('Prototype Reynolds number (–) = ', format(B10, ".8g"), sep="")
