from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 100  # Current density (A/m²)
B2 = 0.8  # Concentration ratio R/L
B3 = 2  # Conductivity (S/m)
B4 = 1  # Gap (mm)
B5 = 0.4  # Cation transference
B6 = 1.3  # Thermodynamic factor
B7 = B1 * B4 / B3  # Ohmic drop (mV)
B8 = (1 - B5) * B6  # Coupled factor
B9 = log(B2)  # Log concentration ratio
B10 = -2000 * 8.314 * 300 * B8 * B9 / 96485  # Concentration drop (mV)
B11 = B7 + B10  # Probe drop (mV)

print('Ohmic drop (mV) = ', format(B7, '.8g'), sep='')
print('Coupled factor = ', format(B8, '.8g'), sep='')
print('Log concentration ratio = ', format(B9, '.8g'), sep='')
print('Concentration drop (mV) = ', format(B10, '.8g'), sep='')
print('Probe drop (mV) = ', format(B11, '.8g'), sep='')

def response(B1):
    B7 = B1 * B4 / B3
    B8 = (1 - B5) * B6
    B9 = log(B2)
    B10 = -2000 * 8.314 * 300 * B8 * B9 / 96485
    B11 = B7 + B10
    return B11
xs = [-200, -195, -190, -185, -180, -175, -170, -165, -160, -155, -150, -145, -140, -135, -130, -125, -120, -115, -110, -105, -100, -95, -90, -85, -80, -75, -70, -65, -60, -55, -50, -45, -40, -35, -30, -25, -20, -15, -10, -5, 0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120, 125, 130, 135, 140, 145, 150, 155, 160, 165, 170, 175, 180, 185, 190, 195, 200]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Current density (A/m²)')
plt.ylabel('Probe drop (mV)')
plt.tight_layout()
plt.show()
