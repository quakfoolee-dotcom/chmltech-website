from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 20  # Potential gradient (V/m)
B2 = 1  # Velocity (µm/s)
B3 = 10  # Concentration (mol/m³)
B4 = -5000  # Concentration gradient (mol/m⁴)
B5 = 1.2  # Diffusivity (10⁻⁹ m²/s)
B6 = -B5 * B4 / 1000  # Diffusive flux (µmol/(m² s))
B7 = -B5 * B3 * B1 * 96485 / (1000 * 8.314 * 300)  # Migrational flux (µmol/(m² s))
B8 = B3 * B2  # Advective flux (µmol/(m² s))
B9 = B6 + B7 + B8  # Tracer flux (µmol/(m² s))
B10 = 96485 * B9 / 1000000  # Tracer current density (A/m²)

print('Diffusive flux (µmol/(m² s)) = ', format(B6, '.8g'), sep='')
print('Migrational flux (µmol/(m² s)) = ', format(B7, '.8g'), sep='')
print('Advective flux (µmol/(m² s)) = ', format(B8, '.8g'), sep='')
print('Tracer flux (µmol/(m² s)) = ', format(B9, '.8g'), sep='')
print('Tracer current density (A/m²) = ', format(B10, '.8g'), sep='')

def response(B1):
    B6 = -B5 * B4 / 1000
    B7 = -B5 * B3 * B1 * 96485 / (1000 * 8.314 * 300)
    B8 = B3 * B2
    B9 = B6 + B7 + B8
    B10 = 96485 * B9 / 1000000
    return B10
xs = [-50, -49, -48, -47, -46, -45, -44, -43, -42, -41, -40, -39, -38, -37, -36, -35, -34, -33, -32, -31, -30, -29, -28, -27, -26, -25, -24, -23, -22, -21, -20, -19, -18, -17, -16, -15, -14, -13, -12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Potential gradient (V/m)')
plt.ylabel('Tracer current density (A/m²)')
plt.tight_layout()
plt.show()
