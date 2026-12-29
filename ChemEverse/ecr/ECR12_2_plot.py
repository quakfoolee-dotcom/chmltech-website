from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 200  # Thickness (µm)
B2 = 0.1  # Rate (1/s)
B3 = 1  # Diffusivity (10⁻⁹ m²/s)
B4 = 40  # Face concentration (mol/m³)
B5 = sqrt(1000 * B3 / B2)  # Penetration length (µm)
B6 = B1 / B5  # Thiele modulus
B7 = (1 - exp(-2 * B6)) / (1 + exp(-2 * B6))  # Plateau fraction
B8 = B7 / B6  # Effectiveness
B9 = 2 * B4 * exp(-B6) / (1 + exp(-2 * B6))  # Back concentration (mol/m³)
B10 = 96485 * B2 * B4 * B1 * B8 / 1000000  # Geometric current (A/m²)

print('Penetration length (µm) = ', format(B5, '.8g'), sep='')
print('Thiele modulus = ', format(B6, '.8g'), sep='')
print('Plateau fraction = ', format(B7, '.8g'), sep='')
print('Effectiveness = ', format(B8, '.8g'), sep='')
print('Back concentration (mol/m³) = ', format(B9, '.8g'), sep='')
print('Geometric current (A/m²) = ', format(B10, '.8g'), sep='')

def response(B1):
    B5 = sqrt(1000 * B3 / B2)
    B6 = B1 / B5
    B7 = (1 - exp(-2 * B6)) / (1 + exp(-2 * B6))
    B8 = B7 / B6
    B9 = 2 * B4 * exp(-B6) / (1 + exp(-2 * B6))
    B10 = 96485 * B2 * B4 * B1 * B8 / 1000000
    return B10
xs = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 210, 220, 230, 240, 250, 260, 270, 280, 290, 300, 310, 320, 330, 340, 350, 360, 370, 380, 390, 400, 410, 420, 430, 440, 450, 460, 470, 480, 490, 500]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Thickness (µm)')
plt.ylabel('Geometric current (A/m²)')
plt.tight_layout()
plt.show()
