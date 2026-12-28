from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 8.0  # Required permeate (m³/h)
B2 = 3.2  # Cake resistance (10¹²/m)
B3 = 115.0  # Pressure difference (kPa)
B4 = 3.3  # Viscosity (mPa s)
B5 = 1.5 + B2  # Total resistance (10¹²/m)
B6 = B3 * 1000 / (B4 * 0.001 * B5 * 10 ** 12)  # Darcy flux (m/s)
B7 = B6 * 3600000  # Instantaneous flux (L/m²/h)
B8 = 0.8 * B7  # Effective flux (L/m²/h)
B9 = 1000 * B1 * 1.5 / (B8 * B5)  # Clean area equivalent (m²)
B10 = 1000 * B1 / B8  # Required installed area (m²)

print('Total resistance (10¹²/m) = ', format(B5, ".8g"), sep="")
print('Darcy flux (m/s) = ', format(B6, ".8g"), sep="")
print('Instantaneous flux (L/m²/h) = ', format(B7, ".8g"), sep="")
print('Effective flux (L/m²/h) = ', format(B8, ".8g"), sep="")
print('Clean area equivalent (m²) = ', format(B9, ".8g"), sep="")
print('Required installed area (m²) = ', format(B10, ".8g"), sep="")
