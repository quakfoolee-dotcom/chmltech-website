from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 10  # Elapsed time (ms)
B2 = 60  # Diffuse capacitance (µF/cm²)
B3 = 20  # Compact capacitance (µF/cm²)
B4 = 10  # Area (cm²)
B5 = 100  # Resistance (Ω)
B6 = 10  # Step (mV)
B7 = B2 * B3 / (B2 + B3)  # Combined areal capacitance (µF/cm²)
B8 = B7 * B4  # Total capacitance (µF)
B9 = B5 * B8 / 1000  # Time constant (ms)
B10 = exp(-B1 / B9)  # Remaining fraction
B11 = 1000 * B6 * B10 / B5  # Lead current (µA)
B12 = B8 * B6 * (1 - B10) / 1000  # Stored charge (µC)

print('Combined areal capacitance (µF/cm²) = ', format(B7, '.8g'), sep='')
print('Total capacitance (µF) = ', format(B8, '.8g'), sep='')
print('Time constant (ms) = ', format(B9, '.8g'), sep='')
print('Remaining fraction = ', format(B10, '.8g'), sep='')
print('Lead current (µA) = ', format(B11, '.8g'), sep='')
print('Stored charge (µC) = ', format(B12, '.8g'), sep='')

def response(B1):
    B7 = B2 * B3 / (B2 + B3)
    B8 = B7 * B4
    B9 = B5 * B8 / 1000
    B10 = exp(-B1 / B9)
    B11 = 1000 * B6 * B10 / B5
    B12 = B8 * B6 * (1 - B10) / 1000
    return B12
xs = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Elapsed time (ms)')
plt.ylabel('Stored charge (µC)')
plt.tight_layout()
plt.show()
