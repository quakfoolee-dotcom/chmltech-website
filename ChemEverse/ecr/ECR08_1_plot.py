from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 80  # Draw (% of limit)
B2 = 75  # Film thickness (µm)
B3 = 40  # Bulk oxidant (mol/m³)
B4 = 1.5  # Diffusivity (10⁻⁹ m²/s)
B5 = B4 * 0.001 / B2  # Transfer coefficient (m/s)
B6 = 96485 * B5 * B3  # Transport limit (A/m²)
B7 = B1 / 100  # Draw fraction
B8 = B7 * B6  # Target current density (A/m²)
B9 = B3 * (1 - B7)  # Surface oxidant (mol/m³)
B10 = -(8314 * 300 / 96485) * log(1 - B7)  # Concentration loss (mV)

print('Transfer coefficient (m/s) = ', format(B5, '.8g'), sep='')
print('Transport limit (A/m²) = ', format(B6, '.8g'), sep='')
print('Draw fraction = ', format(B7, '.8g'), sep='')
print('Target current density (A/m²) = ', format(B8, '.8g'), sep='')
print('Surface oxidant (mol/m³) = ', format(B9, '.8g'), sep='')
print('Concentration loss (mV) = ', format(B10, '.8g'), sep='')

def response(B1):
    B5 = B4 * 0.001 / B2
    B6 = 96485 * B5 * B3
    B7 = B1 / 100
    B8 = B7 * B6
    B9 = B3 * (1 - B7)
    B10 = -(8314 * 300 / 96485) * log(1 - B7)
    return B10
xs = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Draw (% of limit)')
plt.ylabel('Concentration loss (mV)')
plt.tight_layout()
plt.show()
