from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 10  # Right molality (mmol/kg)
B2 = 1  # Left molality (mmol/kg)
B3 = 0.8  # Coefficient ratio R/L (1)
B4 = 300  # Temperature (K)
B5 = B1 / B2  # Molality ratio
B6 = B3 * B5  # Activity ratio
B7 = log(B6)  # Log activity ratio
B8 = 8.314462618 * B4 * B7  # Chemical work (J/mol)
B9 = -1000 * 8.314462618 * B4 * log(B5) / 96485.33212  # Concentration-only voltage (mV)
B10 = -1000 * 8.314462618 * B4 * log(B3) / 96485.33212  # Activity correction (mV)
B11 = -1000 * B8 / 96485.33212  # Equilibrium voltage (mV)

print('Molality ratio = ', format(B5, '.8g'), sep='')
print('Activity ratio = ', format(B6, '.8g'), sep='')
print('Log activity ratio = ', format(B7, '.8g'), sep='')
print('Chemical work (J/mol) = ', format(B8, '.8g'), sep='')
print('Concentration-only voltage (mV) = ', format(B9, '.8g'), sep='')
print('Activity correction (mV) = ', format(B10, '.8g'), sep='')
print('Equilibrium voltage (mV) = ', format(B11, '.8g'), sep='')

def response(B1):
    B5 = B1 / B2
    B6 = B3 * B5
    B7 = log(B6)
    B8 = 8.314462618 * B4 * B7
    B9 = -1000 * 8.314462618 * B4 * log(B5) / 96485.33212
    B10 = -1000 * 8.314462618 * B4 * log(B3) / 96485.33212
    B11 = -1000 * B8 / 96485.33212
    return B11
xs = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Right molality (mmol/kg)')
plt.ylabel('Equilibrium voltage (mV)')
plt.tight_layout()
plt.show()
