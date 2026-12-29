from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 20  # Concentration ratio O/R
B2 = 0.5  # Coefficient ratio
B3 = 210  # Reference (mV)
B4 = 2  # Junction (mV)
B5 = B1 * B2  # Activity ratio
B6 = 1000 * 8.314 * 300 * log(B5) / 96485  # Redox shift (mV)
B7 = 600 + B6  # Indicator potential (mV)
B8 = B7 - B3  # Electrode difference (mV)
B9 = B8 + B4  # Meter reading (mV)

print('Activity ratio = ', format(B5, '.8g'), sep='')
print('Redox shift (mV) = ', format(B6, '.8g'), sep='')
print('Indicator potential (mV) = ', format(B7, '.8g'), sep='')
print('Electrode difference (mV) = ', format(B8, '.8g'), sep='')
print('Meter reading (mV) = ', format(B9, '.8g'), sep='')

def response(B1):
    B5 = B1 * B2
    B6 = 1000 * 8.314 * 300 * log(B5) / 96485
    B7 = 600 + B6
    B8 = B7 - B3
    B9 = B8 + B4
    return B9
xs = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0, 10.5, 11.0, 11.5, 12.0, 12.5, 13.0, 13.5, 14.0, 14.5, 15.0, 15.5, 16.0, 16.5, 17.0, 17.5, 18.0, 18.5, 19.0, 19.5, 20.0, 20.5, 21.0, 21.5, 22.0, 22.5, 23.0, 23.5, 24.0, 24.5, 25.0, 25.5, 26.0, 26.5, 27.0, 27.5, 28.0, 28.5, 29.0, 29.5, 30.0]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Concentration ratio O/R')
plt.ylabel('Meter reading (mV)')
plt.tight_layout()
plt.show()
