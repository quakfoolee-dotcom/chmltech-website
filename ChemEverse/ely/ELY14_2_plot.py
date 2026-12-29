from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = -10.0  # Standard reaction energy (kJ/mol)
B2 = 0.9  # Mean ionic coefficient
B3 = 320.0  # Temperature (K)
B4 = 20.0  # Each initial total (mmol/L)
B5 = 0.008314462618 * B3  # Thermal energy scale (kJ/mol)
B6 = 2 * B5 * log(B2)  # Medium shift (kJ/mol)
B7 = exp(-(B1 + B6) / (2 * B5))  # Equilibrium ratio
B8 = B7 / (1 + B7)  # Optimal fraction
B9 = B4 * B8  # Extent concentration (mmol/L)
B10 = -2 * B5 * log(1 + B7)  # Minimum finite Gibbs change (kJ/mol)
B11 = 2 * B5 / (B8 * (1 - B8))  # Local curvature (kJ/mol)
B12 = 100 * B8  # Equilibrium conversion (%)

print('Thermal energy scale (kJ/mol) = ', format(B5, '.8g'), sep='')
print('Medium shift (kJ/mol) = ', format(B6, '.8g'), sep='')
print('Equilibrium ratio = ', format(B7, '.8g'), sep='')
print('Optimal fraction = ', format(B8, '.8g'), sep='')
print('Extent concentration (mmol/L) = ', format(B9, '.8g'), sep='')
print('Minimum finite Gibbs change (kJ/mol) = ', format(B10, '.8g'), sep='')
print('Local curvature (kJ/mol) = ', format(B11, '.8g'), sep='')
print('Equilibrium conversion (%) = ', format(B12, '.8g'), sep='')

def response(B1):
    B5 = 0.008314462618 * B3
    B6 = 2 * B5 * log(B2)
    B7 = exp(-(B1 + B6) / (2 * B5))
    B8 = B7 / (1 + B7)
    B9 = B4 * B8
    B10 = -2 * B5 * log(1 + B7)
    B11 = 2 * B5 / (B8 * (1 - B8))
    B12 = 100 * B8
    return B12
xs = [-20.0, -19.5, -19.0, -18.5, -18.0, -17.5, -17.0, -16.5, -16.0, -15.5, -15.0, -14.5, -14.0, -13.5, -13.0, -12.5, -12.0, -11.5, -11.0, -10.5, -10.0, -9.5, -9.0, -8.5, -8.0, -7.5, -7.0, -6.5, -6.0, -5.5, -5.0, -4.5, -4.0, -3.5, -3.0, -2.5, -2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0, 10.5, 11.0, 11.5, 12.0, 12.5, 13.0, 13.5, 14.0, 14.5, 15.0, 15.5, 16.0, 16.5, 17.0, 17.5, 18.0, 18.5, 19.0, 19.5, 20.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Standard reaction energy (kJ/mol)')
plt.ylabel('Equilibrium conversion (%)')
plt.tight_layout()
plt.show()
