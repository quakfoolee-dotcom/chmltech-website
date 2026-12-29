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
