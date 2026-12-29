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
