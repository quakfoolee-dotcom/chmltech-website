from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 250  # Current (A)
B2 = 100  # Series cells
B3 = 1.75  # Cell voltage (V)
B4 = 96  # Faradaic yield (%)
B5 = 95  # Rectifier efficiency (%)
B6 = 5  # Auxiliary power (kW)
B7 = 99  # Collection recovery (%)
B8 = B1 * B2 * 3600 / 192970  # Ideal hydrogen (mol/h)
B9 = B8 * B4 / 100  # Hydrogen formed (mol/h)
B10 = B9 * 2.016 / 1000  # Mass formed (kg/h)
B11 = B10 * B7 / 100  # Mass delivered (kg/h)
B12 = B1 * B2 * B3 / 1000  # DC power (kW)
B13 = B12 * 100 / B5 + B6  # AC power (kW)
B14 = B13 / B11  # Specific electricity (kWh/kg)

print('Ideal hydrogen (mol/h) = ', format(B8, '.8g'), sep='')
print('Hydrogen formed (mol/h) = ', format(B9, '.8g'), sep='')
print('Mass formed (kg/h) = ', format(B10, '.8g'), sep='')
print('Mass delivered (kg/h) = ', format(B11, '.8g'), sep='')
print('DC power (kW) = ', format(B12, '.8g'), sep='')
print('AC power (kW) = ', format(B13, '.8g'), sep='')
print('Specific electricity (kWh/kg) = ', format(B14, '.8g'), sep='')
