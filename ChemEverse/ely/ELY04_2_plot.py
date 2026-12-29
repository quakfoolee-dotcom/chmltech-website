from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 0.1  # Salt molality (mmol/kg)
B2 = 78.4  # Relative permittivity (1)
B3 = 298  # Temperature (K)
B4 = 997  # Solvent density (kg/m³)
B5 = B1 * B4 / 1000  # Salt concentration (mol/m³)
B6 = 16710.09469 / (B2 * B3)  # Bjerrum length (nm)
B7 = 0.000602214076 * B5  # Each ion density (nm⁻³)
B8 = 8 * 3.141592653589793 * B6 * B7  # Squared screening parameter (nm⁻²)
B9 = 1 / sqrt(B8)  # Debye length (nm)
B10 = -B6 / (2 * B9)  # Log mean coefficient
B11 = exp(B10)  # Mean coefficient

print('Salt concentration (mol/m³) = ', format(B5, '.8g'), sep='')
print('Bjerrum length (nm) = ', format(B6, '.8g'), sep='')
print('Each ion density (nm⁻³) = ', format(B7, '.8g'), sep='')
print('Squared screening parameter (nm⁻²) = ', format(B8, '.8g'), sep='')
print('Debye length (nm) = ', format(B9, '.8g'), sep='')
print('Log mean coefficient = ', format(B10, '.8g'), sep='')
print('Mean coefficient = ', format(B11, '.8g'), sep='')

def response(B1):
    B5 = B1 * B4 / 1000
    B6 = 16710.09469 / (B2 * B3)
    B7 = 0.000602214076 * B5
    B8 = 8 * 3.141592653589793 * B6 * B7
    B9 = 1 / sqrt(B8)
    B10 = -B6 / (2 * B9)
    B11 = exp(B10)
    return B11
xs = [0.02, 0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16, 0.18, 0.2, 0.22, 0.24, 0.26, 0.28, 0.3, 0.32, 0.34, 0.36, 0.38, 0.4, 0.42, 0.44, 0.46, 0.48, 0.5, 0.52, 0.54, 0.56, 0.58, 0.6, 0.62, 0.64, 0.66, 0.68, 0.7, 0.72, 0.74, 0.76, 0.78, 0.8, 0.82, 0.84, 0.86, 0.88, 0.9, 0.92, 0.94, 0.96, 0.98, 1.0, 1.02, 1.04, 1.06, 1.08, 1.1, 1.12, 1.14, 1.16, 1.18, 1.2, 1.22, 1.24, 1.26, 1.28, 1.3, 1.32, 1.34, 1.36, 1.38, 1.4, 1.42, 1.44, 1.46, 1.48, 1.5, 1.52, 1.54, 1.56, 1.58, 1.6, 1.62, 1.64, 1.66, 1.68, 1.7, 1.72, 1.74, 1.76, 1.78, 1.8, 1.82, 1.84, 1.86, 1.88, 1.9, 1.92, 1.94, 1.96, 1.98, 2.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Salt molality (mmol/kg)')
plt.ylabel('Mean coefficient')
plt.tight_layout()
plt.show()
