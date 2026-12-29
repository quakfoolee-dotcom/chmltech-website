from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = -50  # Overpotential (mV)
B2 = 0.65  # Anodic coefficient
B3 = 10  # Exchange density (A/m²)
B4 = 300  # Temperature (K)
B5 = 1000 * 8.314 * B4 / 96485  # Thermal voltage (mV)
B6 = B1 / B5  # Scaled drive
B7 = B3 * exp(B2 * B6)  # Anodic magnitude (A/m²)
B8 = B3 * exp((B2 - 1) * B6)  # Cathodic magnitude (A/m²)
B9 = B7 - B8  # Net current density (A/m²)

print('Thermal voltage (mV) = ', format(B5, '.8g'), sep='')
print('Scaled drive = ', format(B6, '.8g'), sep='')
print('Anodic magnitude (A/m²) = ', format(B7, '.8g'), sep='')
print('Cathodic magnitude (A/m²) = ', format(B8, '.8g'), sep='')
print('Net current density (A/m²) = ', format(B9, '.8g'), sep='')

def response(B1):
    B5 = 1000 * 8.314 * B4 / 96485
    B6 = B1 / B5
    B7 = B3 * exp(B2 * B6)
    B8 = B3 * exp((B2 - 1) * B6)
    B9 = B7 - B8
    return B9
xs = [-150, -145, -140, -135, -130, -125, -120, -115, -110, -105, -100, -95, -90, -85, -80, -75, -70, -65, -60, -55, -50, -45, -40, -35, -30, -25, -20, -15, -10, -5, 0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120, 125, 130, 135, 140, 145, 150]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Overpotential (mV)')
plt.ylabel('Net current density (A/m²)')
plt.tight_layout()
plt.show()
